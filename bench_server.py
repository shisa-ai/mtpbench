#!/usr/bin/env python3
import argparse
import hashlib
import json
import statistics
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


def read_prompts(path):
    prompts = []
    with Path(path).open("r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            item = json.loads(line)
            if "id" not in item or "messages" not in item:
                raise ValueError(f"{path}:{line_no}: expected id and messages")
            prompts.append(item)
    return prompts


def post_json(url, payload, timeout):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def content_from_response(resp):
    choice = resp["choices"][0]
    if "message" in choice:
        msg = choice["message"]
        reasoning = msg.get("reasoning_content") or ""
        content = msg.get("content") or ""
        return reasoning + content
    return choice.get("text") or ""


def run_one(args, prompt, repeat_index):
    payload = {
        "model": args.model,
        "messages": prompt["messages"],
        "temperature": args.temperature,
        "top_k": args.top_k,
        "top_p": args.top_p,
        "min_p": args.min_p,
        "max_tokens": args.max_tokens,
        "seed": args.seed,
        "stream": False,
        "cache_prompt": False,
    }
    if args.extra:
        payload.update(json.loads(args.extra))

    t0 = time.perf_counter()
    resp = post_json(args.url.rstrip("/") + "/v1/chat/completions", payload, args.timeout)
    wall_s = time.perf_counter() - t0

    content = content_from_response(resp)
    timings = resp.get("timings") or resp.get("__verbose", {}).get("timings") or {}
    predicted_n = timings.get("predicted_n") or resp.get("usage", {}).get("completion_tokens")
    wall_tps = (predicted_n / wall_s) if predicted_n else None
    draft_n = timings.get("draft_n", 0) or 0
    draft_accepted = timings.get("draft_n_accepted", 0) or 0

    return {
        "id": prompt["id"],
        "category": prompt.get("category", "uncategorized"),
        "repeat": repeat_index,
        "seed": args.seed,
        "wall_s": wall_s,
        "wall_tokens_per_second": wall_tps,
        "content_sha256": hashlib.sha256(content.encode("utf-8")).hexdigest(),
        "content_chars": len(content),
        "timings": timings,
        "draft_acceptance": (draft_accepted / draft_n) if draft_n else None,
    }


def fmt_float(value, digits=2):
    if value is None:
        return "-"
    return f"{value:.{digits}f}"


def summarize(results):
    pred = [
        r["timings"].get("predicted_per_second")
        for r in results
        if r.get("timings", {}).get("predicted_per_second")
    ]
    wall = [r["wall_tokens_per_second"] for r in results if r.get("wall_tokens_per_second")]
    draft_total = sum((r.get("timings", {}).get("draft_n") or 0) for r in results)
    draft_acc = sum((r.get("timings", {}).get("draft_n_accepted") or 0) for r in results)
    pred_n = sum((r.get("timings", {}).get("predicted_n") or 0) for r in results)
    pred_ms = sum((r.get("timings", {}).get("predicted_ms") or 0.0) for r in results)
    return {
        "requests": len(results),
        "predicted_per_second_median": statistics.median(pred) if pred else None,
        "predicted_per_second_mean": statistics.mean(pred) if pred else None,
        "predicted_per_second_weighted": (1000.0 * pred_n / pred_ms) if pred_ms else None,
        "wall_tokens_per_second_median": statistics.median(wall) if wall else None,
        "draft_n": draft_total,
        "draft_n_accepted": draft_acc,
        "draft_acceptance": (draft_acc / draft_total) if draft_total else None,
    }


def summarize_by_category(results):
    grouped = {}
    for result in results:
        grouped.setdefault(result.get("category", "uncategorized"), []).append(result)
    return {category: summarize(items) for category, items in sorted(grouped.items())}


def print_table(results, summary):
    print("| category | prompt | pred t/s | wall t/s | draft acc | sha256 |")
    print("| --- | --- | ---: | ---: | ---: | --- |")
    for r in results:
        t = r.get("timings", {})
        acc = r.get("draft_acceptance")
        print(
            f"| {r.get('category', 'uncategorized')} | "
            f"{r['id']}#{r['repeat']} | "
            f"{fmt_float(t.get('predicted_per_second'))} | "
            f"{fmt_float(r.get('wall_tokens_per_second'))} | "
            f"{fmt_float(acc, 3)} | "
            f"{r['content_sha256'][:12]} |"
        )
    print()
    print(
        "summary: "
        f"median_pred_tps={fmt_float(summary['predicted_per_second_median'])}, "
        f"weighted_pred_tps={fmt_float(summary['predicted_per_second_weighted'])}, "
        f"median_wall_tps={fmt_float(summary['wall_tokens_per_second_median'])}, "
        f"draft_acceptance={fmt_float(summary['draft_acceptance'], 3)}"
    )


def main():
    ap = argparse.ArgumentParser(description="Run deterministic coding-prompt timing requests against llama-server.")
    ap.add_argument("--url", default="http://127.0.0.1:8001")
    ap.add_argument("--model", default="qwen36")
    ap.add_argument("--prompts", default=str(Path.home() / "mtpbench" / "prompts.jsonl"))
    ap.add_argument("--out", default=None, help="write full JSON result")
    ap.add_argument("--max-tokens", type=int, default=512)
    ap.add_argument("--seed", type=int, default=12345)
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--top-k", type=int, default=1)
    ap.add_argument("--top-p", type=float, default=1.0)
    ap.add_argument("--min-p", type=float, default=0.0)
    ap.add_argument("--repeat", type=int, default=1)
    ap.add_argument("--warmup", action="store_true")
    ap.add_argument("--timeout", type=float, default=600.0)
    ap.add_argument("--extra", default=None, help="JSON object merged into every request")
    args = ap.parse_args()

    prompts = read_prompts(args.prompts)
    if not prompts:
        raise SystemExit("no prompts found")

    if args.warmup:
        warm = {
            "id": "warmup",
            "messages": [{"role": "user", "content": "Write a Python function add(a, b). Return only code."}],
        }
        run_one(args, warm, 0)

    results = []
    for i in range(args.repeat):
        for prompt in prompts:
            try:
                result = run_one(args, prompt, i)
            except urllib.error.URLError as e:
                print(f"request failed for {prompt['id']}: {e}", file=sys.stderr)
                return 1
            results.append(result)
            tps = result.get("timings", {}).get("predicted_per_second")
            print(f"{prompt['id']}#{i}: pred_tps={fmt_float(tps)} sha={result['content_sha256'][:12]}", file=sys.stderr)

    summary = summarize(results)
    category_summary = summarize_by_category(results)
    output = {
        "config": {
            "url": args.url,
            "model": args.model,
            "prompts": args.prompts,
            "max_tokens": args.max_tokens,
            "seed": args.seed,
            "temperature": args.temperature,
            "top_k": args.top_k,
            "top_p": args.top_p,
            "min_p": args.min_p,
            "repeat": args.repeat,
        },
        "summary": summary,
        "category_summary": category_summary,
        "results": results,
    }

    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(output, indent=2), encoding="utf-8")

    print_table(results, summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
