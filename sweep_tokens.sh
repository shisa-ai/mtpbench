#!/usr/bin/env bash
set -euo pipefail

ROOT="${ROOT:-$HOME/mtpbench}"
TOKENS="${TOKENS:-256 512 1024 2048}"
SWEEP_DIR="${SWEEP_DIR:-$ROOT/runs/sweep-$(date +%Y%m%d-%H%M%S)}"

mkdir -p "$SWEEP_DIR"

summary="$SWEEP_DIR/summary.md"
{
  echo "| max_tokens | weighted speedup | median speedup | mtp acceptance | run |"
  echo "| ---: | ---: | ---: | ---: | --- |"
} > "$summary"

for n in $TOKENS; do
  run_dir="$SWEEP_DIR/tokens-$n"
  echo "running MAX_TOKENS=$n" >&2
  RUN_DIR="$run_dir" MAX_TOKENS="$n" "$ROOT/run_pair.sh"

  python3 - "$run_dir" "$n" >> "$summary" <<'PY'
import json
import sys
from pathlib import Path

run = Path(sys.argv[1])
max_tokens = sys.argv[2]
base = json.loads((run / "base.json").read_text())
mtp = json.loads((run / "mtp.json").read_text())

def ratio(a, b):
    return (a / b) if a and b else None

def f(v, digits=3):
    return "-" if v is None else f"{v:.{digits}f}"

bs = base["summary"]
ms = mtp["summary"]
weighted = ratio(ms.get("predicted_per_second_weighted"), bs.get("predicted_per_second_weighted"))
median = ratio(ms.get("predicted_per_second_median"), bs.get("predicted_per_second_median"))
acc = ms.get("draft_acceptance")
print(f"| {max_tokens} | {f(weighted)}x | {f(median)}x | {f(acc)} | {run} |")
PY
done

cat "$summary"
