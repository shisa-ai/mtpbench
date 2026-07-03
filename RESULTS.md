# mtpbench Results

This file ships a worked example: **Gemma 4 31B** on an AMD RX 7900 XTX, comparing Q4_0 (QAT) and Q4_K_M targets with a Gemma 4 31B Q8_0 MTP draft model. The full per-request JSON and server logs for these runs are checked in under [`runs/`](./runs/) so the numbers below are fully reproducible from the raw data.

**Hardware:** AMD Radeon RX 7900 XTX (24560 MiB)
**Target models:** `gemma-4-31B-it-Q4_K_M.gguf` and `gemma-4-31B-it-Q4_0-qat.gguf`
**Draft model:** `Janvitos/gemma-4-31B-it-qat-assistant-MTP-Q8_0-GGUF`

### Summary Comparison

| Metric | Q4_0 QAT (AR) | Q4_0 QAT (MTP) | Q4_K_M (AR) | Q4_K_M (MTP) |
|--------|---------------|----------------|-------------|--------------|
| Median pred t/s | 33.95 | 78.18 | 30.59 | 34.55 |
| Weighted pred t/s | 33.87 | 78.37 | 30.58 | 34.37 |
| **Speedup (MTP/AR)** | **2.30x** | — | **1.13x** | — |
| Draft acceptance | — | 56.2% | — | 41.6% |

### Key Findings

**Q4_0 QAT** (quantization-aware training) sees massive MTP speedups:
- 2.30x median speedup
- 56.2% draft acceptance
- Code tasks: 2.64x speedup, 66.5% acceptance

**Q4_K_M** (standard quantization) sees minimal MTP benefit:
- 1.13x median speedup (barely faster)
- 41.6% draft acceptance
- General EN: actually **slower** with MTP (0.99x)

### Why the difference?

The MTP draft model was trained/optimized for the **Q4_0 QAT** quantization. It's essentially a distilled version of the Q4_0 QAT target model, so:

1. **Better alignment** — The draft model's token distributions match the Q4_0 QAT target more closely
2. **Higher acceptance** — 56% vs 42% means more drafts get accepted, fewer rejections
3. **Quantization noise** — Q4_K_M has different quantization artifacts than Q4_0 QAT, making the draft model's predictions less accurate

### Recommendation

If you want to use MTP with Gemma 4 31B on this hardware:
- **Use Q4_0 QAT** for the target model (massive 2.3x speedup)
- The Q4_K_M version doesn't benefit much from MTP (only 13% faster)
- The Q8_0 MTP draft model is specifically aligned with the Q4_0 QAT target

---

## Q4_0 QAT — Full Per-Prompt Results

| Category | Prompt | Base pred t/s | MTP pred t/s | Speedup | Draft acc |
|----------|--------|---------------|--------------|---------|-----------|
| code | code_merge_intervals#0 | 33.99 | 97.56 | 2.87x | 73.8% |
| code | code_topological_sort#0 | 33.97 | 97.12 | 2.86x | 73.4% |
| code | code_markdown_table#0 | 33.88 | 89.75 | 2.65x | 66.8% |
| code | code_lru_cache#0 | 33.97 | 77.74 | 2.29x | 55.1% |
| mixed_ja_en | mixed_ja_en_translate#0 | 33.83 | 86.43 | 2.55x | 63.7% |
| mixed_ja_en | mixed_ja_en_review#0 | 33.44 | 78.62 | 2.35x | 59.6% |
| general_en | general_en_explain#0 | 33.73 | 70.16 | 2.08x | 48.0% |
| general_en | general_en_plan#0 | 33.95 | 69.85 | 2.06x | 47.8% |
| general_ja | general_ja_explain#0 | 33.95 | 67.27 | 1.98x | 45.4% |
| general_ja | general_ja_plan#0 | 33.97 | 65.23 | 1.92x | 43.5% |

### Q4_0 QAT — Per-Category Summary

| Category | Base weighted pred t/s | MTP weighted pred t/s | Speedup | MTP draft acc |
|----------|------------------------|----------------------|---------|---------------|
| Code | 33.95 | 89.78 | 2.64x | 66.5% |
| Mixed JA/EN | 33.64 | 82.34 | 2.45x | 61.6% |
| General EN | 33.84 | 70.01 | 2.07x | 47.9% |
| General JA | 33.96 | 66.23 | 1.95x | 44.5% |

---

## Q4_K_M — Full Per-Prompt Results

| Category | Prompt | Base pred t/s | MTP pred t/s | Speedup | Draft acc |
|----------|--------|---------------|--------------|---------|-----------|
| code | code_topological_sort#0 | 30.67 | 42.26 | 1.38x | 54.6% |
| code | code_merge_intervals#0 | 30.72 | 38.65 | 1.26x | 48.4% |
| code | code_markdown_table#0 | 30.62 | 37.04 | 1.21x | 46.5% |
| code | code_lru_cache#0 | 30.52 | 36.34 | 1.19x | 44.9% |
| mixed_ja_en | mixed_ja_en_translate#0 | 30.53 | 37.05 | 1.21x | 46.4% |
| mixed_ja_en | mixed_ja_en_review#0 | 30.47 | 32.76 | 1.08x | 38.8% |
| general_ja | general_ja_plan#0 | 30.57 | 31.68 | 1.04x | 37.7% |
| general_ja | general_ja_explain#0 | 30.60 | 31.48 | 1.03x | 36.5% |
| general_en | general_en_explain#0 | 30.54 | 30.36 | 0.99x | 34.7% |
| general_en | general_en_plan#0 | 30.62 | 30.27 | 0.99x | 34.4% |

### Q4_K_M — Per-Category Summary

| Category | Base weighted pred t/s | MTP weighted pred t/s | Speedup | MTP draft acc |
|----------|------------------------|----------------------|---------|---------------|
| Code | 30.63 | 38.44 | 1.26x | 48.4% |
| Mixed JA/EN | 30.50 | 34.76 | 1.14x | 42.3% |
| General JA | 30.59 | 31.58 | 1.03x | 37.1% |
| General EN | 30.58 | 30.31 | 0.99x | 34.5% |

---

## Raw Run Directories

- Q4_0 QAT: [`runs/20260629-145145/`](./runs/20260629-145145/)
- Q4_K_M: [`runs/20260629-152314/`](./runs/20260629-152314/)

The earlier `runs/2026051[89]-*` and `runs/cache-sweep-*` directories are Qwen3.6 27B (Q4_K_M) runs from initial bring-up; they're retained for completeness but are not summarized here.
