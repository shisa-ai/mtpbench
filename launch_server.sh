#!/usr/bin/env bash
set -euo pipefail

MODE="${1:-base}"
if [[ $# -gt 0 ]]; then
  shift
fi

LLAMA_CPP_DIR="${LLAMA_CPP_DIR:-$HOME/llama.cpp}"
SERVER_BIN="${SERVER_BIN:-$LLAMA_CPP_DIR/build/bin/llama-server}"
MODEL="${MODEL:-$HOME/models/gguf/Qwen3.6-27B-Q4_K_M.gguf}"
HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-8001}"
ALIAS="${ALIAS:-qwen36}"
CTX_SIZE="${CTX_SIZE:-4096}"
GPU_LAYERS="${GPU_LAYERS:-99}"
FLASH_ATTN="${FLASH_ATTN:-on}"
DRAFT_MAX="${DRAFT_MAX:-6}"
DRAFT_MODEL="${DRAFT_MODEL:-}"
CACHE_TYPE_K="${CACHE_TYPE_K:-f16}"
CACHE_TYPE_V="${CACHE_TYPE_V:-f16}"
DRAFT_CACHE_TYPE_K="${DRAFT_CACHE_TYPE_K:-}"
DRAFT_CACHE_TYPE_V="${DRAFT_CACHE_TYPE_V:-}"
LOG_DIR="${LOG_DIR:-$HOME/mtpbench/runs}"
PID_FILE="${PID_FILE:-$LOG_DIR/server-$MODE.pid}"
LOG_FILE="${LOG_FILE:-$LOG_DIR/server-$MODE.log}"

mkdir -p "$LOG_DIR"

args=(
  "$SERVER_BIN"
  -m "$MODEL"
  -ngl "$GPU_LAYERS"
  -fa "$FLASH_ATTN"
  -ctk "$CACHE_TYPE_K"
  -ctv "$CACHE_TYPE_V"
  -c "$CTX_SIZE"
  --host "$HOST"
  --port "$PORT"
  --alias "$ALIAS"
  --no-cache-prompt
)

if [[ -n "$DRAFT_CACHE_TYPE_K" ]]; then
  args+=(--spec-draft-type-k "$DRAFT_CACHE_TYPE_K")
fi

if [[ -n "$DRAFT_CACHE_TYPE_V" ]]; then
  args+=(--spec-draft-type-v "$DRAFT_CACHE_TYPE_V")
fi

case "$MODE" in
  base|baseline|no-mtp)
    MODE="base"
    ;;
  mtp)
    args+=(--spec-type draft-mtp --spec-draft-n-max "$DRAFT_MAX")
    if [[ -n "$DRAFT_MODEL" ]]; then
      args+=(--spec-draft-model "$DRAFT_MODEL")
    fi
    ;;
  *)
    echo "usage: $0 {base|mtp}" >&2
    exit 2
    ;;
esac

printf 'mode=%s\nmodel=%s\ndraft_model=%s\nurl=http://%s:%s\ncache_k=%s\ncache_v=%s\nlog=%s\n' "$MODE" "$MODEL" "$DRAFT_MODEL" "$HOST" "$PORT" "$CACHE_TYPE_K" "$CACHE_TYPE_V" "$LOG_FILE" >&2

if [[ "${BACKGROUND:-0}" == "1" ]]; then
  "${args[@]}" "$@" >"$LOG_FILE" 2>&1 &
  echo "$!" > "$PID_FILE"
  echo "pid=$(cat "$PID_FILE")" >&2
else
  exec "${args[@]}" "$@"
fi
