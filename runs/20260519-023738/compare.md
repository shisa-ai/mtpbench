| category | prompt | base pred t/s | mtp pred t/s | speedup | mtp draft acc | same output |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| code | code_lru_cache#0 | 25.02 | 39.50 | 1.579x | 0.634 | no |
| code | code_markdown_table#0 | 25.01 | 33.73 | 1.349x | 0.505 | no |
| code | code_merge_intervals#0 | 25.07 | 40.09 | 1.599x | 0.646 | yes |
| code | code_topological_sort#0 | 25.04 | 39.87 | 1.592x | 0.642 | no |
| general_en | general_en_explain#0 | 25.00 | 33.79 | 1.351x | 0.506 | no |
| general_en | general_en_plan#0 | 25.01 | 32.66 | 1.306x | 0.481 | no |
| general_ja | general_ja_explain#0 | 25.01 | 34.58 | 1.383x | 0.524 | no |
| general_ja | general_ja_plan#0 | 25.00 | 31.55 | 1.262x | 0.456 | no |
| mixed_ja_en | mixed_ja_en_review#0 | 24.98 | 40.90 | 1.637x | 0.667 | no |
| mixed_ja_en | mixed_ja_en_translate#0 | 24.99 | 42.01 | 1.681x | 0.692 | no |

summary: median_speedup=1.481x (base=25.01, mtp=37.04), weighted_speedup=1.459x (base=25.01, mtp=36.49), mtp_acceptance=0.567

| category | base weighted pred t/s | mtp weighted pred t/s | speedup | mtp draft acc |
| --- | ---: | ---: | ---: | ---: |
| code | 25.04 | 38.10 | 1.522x | 0.602 |
| general_en | 25.00 | 33.21 | 1.328x | 0.493 |
| general_ja | 25.00 | 32.99 | 1.320x | 0.488 |
| mixed_ja_en | 24.98 | 41.45 | 1.659x | 0.679 |
