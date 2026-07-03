| category | prompt | base pred t/s | mtp pred t/s | speedup | mtp draft acc | same output |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| code | code_lru_cache#0 | 25.17 | 35.30 | 1.402x | 0.519 | no |
| code | code_markdown_table#0 | 25.13 | 28.45 | 1.132x | 0.387 | no |
| code | code_merge_intervals#0 | 25.51 | 35.53 | 1.393x | 0.523 | yes |
| code | code_topological_sort#0 | 25.29 | 35.46 | 1.402x | 0.521 | no |
| general_en | general_en_explain#0 | 25.10 | 28.34 | 1.129x | 0.384 | no |
| general_en | general_en_plan#0 | 25.12 | 26.65 | 1.061x | 0.351 | no |
| general_ja | general_ja_explain#0 | 25.03 | 28.50 | 1.139x | 0.387 | no |
| general_ja | general_ja_plan#0 | 25.08 | 25.53 | 1.018x | 0.329 | no |
| mixed_ja_en | mixed_ja_en_review#0 | 24.98 | 35.71 | 1.429x | 0.528 | no |
| mixed_ja_en | mixed_ja_en_translate#0 | 25.01 | 36.59 | 1.463x | 0.546 | no |

summary: median_speedup=1.270x (base=25.11, mtp=31.90), weighted_speedup=1.234x (base=25.14, mtp=31.04), mtp_acceptance=0.436

| category | base weighted pred t/s | mtp weighted pred t/s | speedup | mtp draft acc |
| --- | ---: | ---: | ---: | ---: |
| code | 25.27 | 33.38 | 1.321x | 0.482 |
| general_en | 25.11 | 27.47 | 1.094x | 0.367 |
| general_ja | 25.05 | 26.93 | 1.075x | 0.357 |
| mixed_ja_en | 25.00 | 36.14 | 1.446x | 0.537 |
