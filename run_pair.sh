#!/usr/bin/env bash
set -euo pipefail

ROOT="${ROOT:-$HOME/mtpbench}"
RUN_DIR="${RUN_DIR:-$ROOT/runs/$(date +%Y%m%d-%H%M%S)}"
HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-8001}"
URL="http://$HOST:$PORT"
MODEL_ALIAS="${ALIAS:-qwen36}"
PROMPTS="${PROMPTS:-$ROOT/prompts.jsonl}"
MAX_TOKENS="${MAX_TOKENS:-512}"
SEED="${SEED:-12345}"
REPEAT="${REPEAT:-1}"
SERVER_START_TIMEOUT="${SERVER_START_TIMEOUT:-600}"

mkdir -p "$RUN_DIR"

server_pid=""
cleanup() {
  if [[ -n "${server_pid:-}" ]] && kill -0 "$server_pid" 2>/dev/null; then
    kill "$server_pid" 2>/dev/null || true
    wait "$server_pid" 2>/dev/null || true
  fi
}
trap cleanup EXIT

wait_for_server() {
  local deadline=$((SECONDS + SERVER_START_TIMEOUT))
  while (( SECONDS < deadline )); do
    if curl -fsS "$URL/health" >/dev/null 2>&1; then
      return 0
    fi
    sleep 2
  done
  echo "server did not become healthy within ${SERVER_START_TIMEOUT}s" >&2
  return 1
}

run_mode() {
  local mode="$1"
  local out="$RUN_DIR/$mode.json"
  local log="$RUN_DIR/server-$mode.log"

  echo "starting $mode server" >&2
  LOG_FILE="$log" "$ROOT/launch_server.sh" "$mode" >"$log" 2>&1 &
  server_pid="$!"
  wait_for_server

  echo "benchmarking $mode" >&2
  "$ROOT/bench_server.py" \
    --url "$URL" \
    --model "$MODEL_ALIAS" \
    --prompts "$PROMPTS" \
    --out "$out" \
    --max-tokens "$MAX_TOKENS" \
    --seed "$SEED" \
    --repeat "$REPEAT" \
    --warmup | tee "$RUN_DIR/$mode.md"

  cleanup
  server_pid=""
}

run_mode base
run_mode mtp

"$ROOT/compare_runs.py" "$RUN_DIR/base.json" "$RUN_DIR/mtp.json" | tee "$RUN_DIR/compare.md"
echo "results: $RUN_DIR"
