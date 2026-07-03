| category | prompt | base pred t/s | mtp pred t/s | speedup | mtp draft acc | same output |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| code | code_lru_cache#0 | 30.52 | 36.34 | 1.191x | 0.449 | yes |
| code | code_markdown_table#0 | 30.62 | 37.04 | 1.210x | 0.465 | no |
| code | code_merge_intervals#0 | 30.72 | 38.65 | 1.258x | 0.484 | yes |
| code | code_topological_sort#0 | 30.67 | 42.26 | 1.378x | 0.546 | no |
| general_en | general_en_explain#0 | 30.54 | 30.36 | 0.994x | 0.347 | yes |
| general_en | general_en_plan#0 | 30.62 | 30.27 | 0.989x | 0.344 | no |
| general_ja | general_ja_explain#0 | 30.60 | 31.48 | 1.029x | 0.365 | no |
| general_ja | general_ja_plan#0 | 30.57 | 31.68 | 1.036x | 0.377 | no |
| mixed_ja_en | mixed_ja_en_review#0 | 30.47 | 32.76 | 1.075x | 0.388 | no |
| mixed_ja_en | mixed_ja_en_translate#0 | 30.53 | 37.05 | 1.213x | 0.464 | yes |

summary: median_speedup=1.130x (base=30.59, mtp=34.55), weighted_speedup=1.124x (base=30.58, mtp=34.37), mtp_acceptance=0.416

| category | base weighted pred t/s | mtp weighted pred t/s | speedup | mtp draft acc |
| --- | ---: | ---: | ---: | ---: |
| code | 30.63 | 38.44 | 1.255x | 0.484 |
| general_en | 30.58 | 30.31 | 0.991x | 0.345 |
| general_ja | 30.59 | 31.58 | 1.032x | 0.371 |
| mixed_ja_en | 30.50 | 34.76 | 1.139x | 0.423 |
