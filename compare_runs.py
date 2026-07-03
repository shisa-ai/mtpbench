#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def f(value, digits=2):
    if value is None:
        return "-"
    return f"{value:.{digits}f}"


def ratio(a, b):
    return (a / b) if a and b else None


def by_key(run):
    return {(r["id"], r["repeat"]): r for r in run["results"]}


def main():
    ap = argparse.ArgumentParser(description="Compare baseline and MTP mtpbench JSON results.")
    ap.add_argument("base")
    ap.add_argument("mtp")
    args = ap.parse_args()

    base = load(args.base)
    mtp = load(args.mtp)
    bmap = by_key(base)
    mmap = by_key(mtp)
    keys = sorted(set(bmap) & set(mmap))

    print("| category | prompt | base pred t/s | mtp pred t/s | speedup | mtp draft acc | same output |")
    print("| --- | --- | ---: | ---: | ---: | ---: | --- |")
    for key in keys:
        b = bmap[key]
        m = mmap[key]
        bt = b.get("timings", {}).get("predicted_per_second")
        mt = m.get("timings", {}).get("predicted_per_second")
        acc = m.get("draft_acceptance")
        same = "yes" if b.get("content_sha256") == m.get("content_sha256") else "no"
        category = m.get("category") or b.get("category") or "uncategorized"
        print(f"| {category} | {key[0]}#{key[1]} | {f(bt)} | {f(mt)} | {f(ratio(mt, bt), 3)}x | {f(acc, 3)} | {same} |")

    bs = base["summary"]
    ms = mtp["summary"]
    base_weighted = bs.get("predicted_per_second_weighted")
    mtp_weighted = ms.get("predicted_per_second_weighted")
    base_median = bs.get("predicted_per_second_median")
    mtp_median = ms.get("predicted_per_second_median")

    print()
    print(
        "summary: "
        f"median_speedup={f(ratio(mtp_median, base_median), 3)}x "
        f"(base={f(base_median)}, mtp={f(mtp_median)}), "
        f"weighted_speedup={f(ratio(mtp_weighted, base_weighted), 3)}x "
        f"(base={f(base_weighted)}, mtp={f(mtp_weighted)}), "
        f"mtp_acceptance={f(ms.get('draft_acceptance'), 3)}"
    )

    base_cats = base.get("category_summary", {})
    mtp_cats = mtp.get("category_summary", {})
    cats = sorted(set(base_cats) & set(mtp_cats))
    if cats:
        print()
        print("| category | base weighted pred t/s | mtp weighted pred t/s | speedup | mtp draft acc |")
        print("| --- | ---: | ---: | ---: | ---: |")
        for cat in cats:
            bw = base_cats[cat].get("predicted_per_second_weighted")
            mw = mtp_cats[cat].get("predicted_per_second_weighted")
            acc = mtp_cats[cat].get("draft_acceptance")
            print(f"| {cat} | {f(bw)} | {f(mw)} | {f(ratio(mw, bw), 3)}x | {f(acc, 3)} |")


if __name__ == "__main__":
    raise SystemExit(main())
