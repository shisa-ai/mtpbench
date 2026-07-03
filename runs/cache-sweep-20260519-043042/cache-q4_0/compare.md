| category | prompt | base pred t/s | mtp pred t/s | speedup | mtp draft acc | same output |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| code | code_lru_cache#0 | 23.95 | 39.98 | 1.669x | 0.765 | no |
| code | code_markdown_table#0 | 23.95 | 40.57 | 1.694x | 0.788 | no |
| code | code_merge_intervals#0 | 23.98 | 41.77 | 1.742x | 0.821 | no |
| code | code_topological_sort#0 | 23.95 | 42.32 | 1.767x | 0.838 | no |
| general_en | general_en_explain#0 | 23.94 | 37.01 | 1.546x | 0.674 | no |
| general_en | general_en_plan#0 | 23.94 | 38.05 | 1.589x | 0.707 | no |
| general_ja | general_ja_explain#0 | 23.94 | 38.03 | 1.588x | 0.707 | no |
| general_ja | general_ja_plan#0 | 23.95 | 37.22 | 1.554x | 0.681 | no |
| mixed_ja_en | mixed_ja_en_review#0 | 23.92 | 40.22 | 1.681x | 0.779 | no |
| mixed_ja_en | mixed_ja_en_translate#0 | 23.93 | 41.08 | 1.716x | 0.806 | yes |

summary: median_speedup=1.675x (base=23.94, mtp=40.10), weighted_speedup=1.651x (base=23.95, mtp=39.54), mtp_acceptance=0.754

| category | base weighted pred t/s | mtp weighted pred t/s | speedup | mtp draft acc |
| --- | ---: | ---: | ---: | ---: |
| code | 23.96 | 41.14 | 1.717x | 0.802 |
| general_en | 23.94 | 37.52 | 1.567x | 0.690 |
| general_ja | 23.94 | 37.62 | 1.571x | 0.694 |
| mixed_ja_en | 23.93 | 40.64 | 1.698x | 0.792 |
