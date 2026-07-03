#!/usr/bin/env bash
set -euo pipefail

ROOT="${ROOT:-$HOME/mtpbench}"
CACHE_TYPES="${CACHE_TYPES:-f16 q8_0 q4_0}"
SWEEP_DIR="${SWEEP_DIR:-$ROOT/runs/cache-sweep-$(date +%Y%m%d-%H%M%S)}"

mkdir -p "$SWEEP_DIR"

summary="$SWEEP_DIR/summary.md"
{
  echo "| cache k/v | base weighted t/s | mtp weighted t/s | mtp speedup | mtp acceptance | run |"
  echo "| --- | ---: | ---: | ---: | ---: | --- |"
} > "$summary"

for typ in $CACHE_TYPES; do
  run_dir="$SWEEP_DIR/cache-$typ"
  echo "running CACHE_TYPE_K=$typ CACHE_TYPE_V=$typ" >&2
  RUN_DIR="$run_dir" CACHE_TYPE_K="$typ" CACHE_TYPE_V="$typ" "$ROOT/run_pair.sh"

  python3 - "$run_dir" "$typ" >> "$summary" <<'PY'
import json
import sys
from pathlib import Path

run = Path(sys.argv[1])
typ = sys.argv[2]
base = json.loads((run / "base.json").read_text())
mtp = json.loads((run / "mtp.json").read_text())

def ratio(a, b):
    return (a / b) if a and b else None

def f(v, digits=3):
    return "-" if v is None else f"{v:.{digits}f}"

bs = base["summary"]
ms = mtp["summary"]
bw = bs.get("predicted_per_second_weighted")
mw = ms.get("predicted_per_second_weighted")
print(f"| {typ}/{typ} | {f(bw, 2)} | {f(mw, 2)} | {f(ratio(mw, bw))}x | {f(ms.get('draft_acceptance'))} | {run} |")
PY
done

cat "$summary"
