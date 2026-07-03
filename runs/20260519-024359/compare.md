| category | prompt | base pred t/s | mtp pred t/s | speedup | mtp draft acc | same output |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| code | code_lru_cache#0 | 24.92 | 35.30 | 1.416x | 0.519 | no |
| code | code_markdown_table#0 | 24.92 | 28.45 | 1.142x | 0.387 | no |
| code | code_merge_intervals#0 | 24.96 | 35.50 | 1.422x | 0.523 | yes |
| code | code_topological_sort#0 | 24.92 | 35.43 | 1.422x | 0.521 | no |
| general_en | general_en_explain#0 | 24.92 | 28.32 | 1.136x | 0.384 | no |
| general_en | general_en_plan#0 | 24.91 | 26.64 | 1.069x | 0.351 | no |
| general_ja | general_ja_explain#0 | 24.92 | 28.51 | 1.144x | 0.387 | no |
| general_ja | general_ja_plan#0 | 24.92 | 25.53 | 1.025x | 0.329 | no |
| mixed_ja_en | mixed_ja_en_review#0 | 24.91 | 35.72 | 1.434x | 0.528 | no |
| mixed_ja_en | mixed_ja_en_translate#0 | 24.90 | 36.60 | 1.470x | 0.546 | no |

summary: median_speedup=1.280x (base=24.92, mtp=31.90), weighted_speedup=1.245x (base=24.92, mtp=31.03), mtp_acceptance=0.436

| category | base weighted pred t/s | mtp weighted pred t/s | speedup | mtp draft acc |
| --- | ---: | ---: | ---: | ---: |
| code | 24.93 | 33.37 | 1.338x | 0.482 |
| general_en | 24.92 | 27.46 | 1.102x | 0.367 |
| general_ja | 24.92 | 26.94 | 1.081x | 0.357 |
| mixed_ja_en | 24.90 | 36.15 | 1.452x | 0.537 |
