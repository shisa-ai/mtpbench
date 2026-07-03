# mtpbench

Small local harness for comparing llama.cpp generation with and without [MTP](https://github.com/ggerganov/llama.cpp) (multi-token prediction / speculative decoding).
Works with any GGUF model that `llama-server` can load; the bundled prompt set covers code, general English, general Japanese, and mixed JA/EN tasks.

The checked-in `RESULTS.md` is a sample benchmark run for **Gemma 4 31B** (Q4_0 QAT vs Q4_K_M, with a Gemma 4 31B Q8_0 MTP draft). See the [Customizing a run](#customizing-a-run) section for how to point it at your own models.

## GPU selection

mtpbench shells out to `llama-server`, so GPU assignment is controlled the same way you'd pick a device for any llama.cpp build.

### Listing available devices

The fastest way to see what's on your system:

```bash
# HIP / ROCm build (default)
~/llama.cpp/llama.cpp-hip/build/bin/llama-server --list-devices
# → ROCm0: AMD Radeon Pro W7900 (46064 MiB)
# → ROCm1: AMD Radeon RX 7900 XTX (24560 MiB)

# Vulkan build
~/llama.cpp/llama.cpp-vulkan/build/bin/llama-server --list-devices
# → Vulkan0: AMD Radeon Pro W7900 (RADV NAVI31) (46080 MiB)
# → Vulkan1: AMD Radeon RX 7900 XTX (RADV NAVI31) (24576 MiB)
```

For more detail you can also use the system tools:

```bash
rocminfo          # ROCm devices
vulkaninfo --summary   # Vulkan devices
```

### Picking a device

The active build is determined by `LLAMA_CPP_DIR` (defaults to `~/llama.cpp`).

**ROCm / HIP build** — set `HIP_VISIBLE_DEVICES` to the device index you want:

```bash
# Run the 7900 XTX (device 1)
HIP_VISIBLE_DEVICES=1 ./run_pair.sh
```

**Vulkan build** — set `GGML_VK_VISIBLE_DEVICES` and point `LLAMA_CPP_DIR` at the Vulkan build:

```bash
GGML_VK_VISIBLE_DEVICES=1 \
  LLAMA_CPP_DIR=~/llama.cpp/llama.cpp-vulkan \
  ./run_pair.sh
```

> **Note:** `run_pair.sh` spawns the server as a background child, so the env var prefix on the script invocation propagates correctly. For manual mode, set the var in the same shell before calling `launch_server.sh`.

### Passing devices directly to llama-server

If you prefer not to use env vars, you can pass the device name via `launch_server.sh`'s `--` trailing args:

```bash
# HIP build — pick ROCm1
~/mtpbench/launch_server.sh base --device ROCm1

# Vulkan build — pick Vulkan1
LLAMA_CPP_DIR=~/llama.cpp/llama.cpp-vulkan \
  ~/mtpbench/launch_server.sh base --device Vulkan1
```

The `--device` flag takes the device name shown by `--list-devices` (e.g. `ROCm1`, `Vulkan1`).

## One-shot comparison

```bash
cd ~/mtpbench
./run_pair.sh
```

## Token-length sweep

```bash
cd ~/mtpbench
TOKENS="256 512 1024 2048" ./sweep_tokens.sh
```

This runs the full base-vs-MTP pair for each `MAX_TOKENS` value and writes a sweep summary under `~/mtpbench/runs/sweep-*`.

## KV-cache sweep

```bash
cd ~/mtpbench
CACHE_TYPES="f16 q8_0 q4_0" DRAFT_MAX=2 ./sweep_cache.sh
```

For bundled self-MTP, `CACHE_TYPE_K`/`CACHE_TYPE_V` are the relevant knobs because the MTP context is created from the target model. `DRAFT_CACHE_TYPE_K`/`DRAFT_CACHE_TYPE_V` are also exposed in `launch_server.sh`, but they matter for explicit separate draft-model runs.

## Customizing a run

All knobs are environment variables consumed by `launch_server.sh` / `run_pair.sh`. Useful overrides:

```bash
MODEL=~/models/gguf/Qwen3.6-27B-Q4_K_M.gguf \
PORT=8001 \
DRAFT_MODEL=~/models/gguf/your-mtp-draft.gguf \
DRAFT_MAX=6 \
CACHE_TYPE_K=f16 \
CACHE_TYPE_V=f16 \
MAX_TOKENS=512 \
SEED=12345 \
REPEAT=1 \
./run_pair.sh
```

Results are written under `~/mtpbench/runs/<timestamp>/`:

- `base.json`, `mtp.json`: full request timings and output hashes
- `base.md`, `mtp.md`: per-run timing tables
- `compare.md`: speedup and output-hash comparison
- `server-base.log`, `server-mtp.log`: server logs

## Manual mode

In one terminal:

```bash
~/mtpbench/launch_server.sh base
```

or, for MTP (bundled self-MTP by default; set `DRAFT_MODEL` to use a separate draft model, as the checked-in Gemma 4 31B results do):

```bash
DRAFT_MODEL=~/models/gguf/gemma-4-31B-it-Q8_0-MTP.gguf ~/mtpbench/launch_server.sh mtp
```

In another terminal:

```bash
~/mtpbench/bench_server.py --out ~/mtpbench/runs/manual.json --warmup
```

The comparison uses server-reported `timings.predicted_per_second`. The client also records wall-clock tokens/sec, `seed`, output SHA-256, and MTP draft acceptance when available.

## Contributing

Bug reports, new prompt sets, and additional reference runs (under `runs/`) are welcome. Please keep per-run output committed as-is so results stay reproducible from the repo.

## License

MIT — see [LICENSE](./LICENSE). Reference results and server logs checked in under [`runs/`](./runs/) are covered by the same license.
