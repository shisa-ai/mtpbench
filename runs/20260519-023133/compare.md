| category | prompt | base pred t/s | mtp pred t/s | speedup | mtp draft acc | same output |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| code | code_lru_cache#0 | 25.23 | 41.55 | 1.647x | 0.784 | no |
| code | code_markdown_table#0 | 25.20 | 39.31 | 1.560x | 0.717 | no |
| code | code_merge_intervals#0 | 25.58 | 43.85 | 1.714x | 0.852 | yes |
| code | code_topological_sort#0 | 25.33 | 42.43 | 1.675x | 0.810 | no |
| general_en | general_en_explain#0 | 25.17 | 39.06 | 1.552x | 0.713 | no |
| general_en | general_en_plan#0 | 25.19 | 37.51 | 1.489x | 0.663 | no |
| general_ja | general_ja_explain#0 | 25.13 | 38.54 | 1.534x | 0.697 | no |
| general_ja | general_ja_plan#0 | 25.16 | 37.46 | 1.489x | 0.663 | no |
| mixed_ja_en | mixed_ja_en_review#0 | 25.06 | 41.22 | 1.645x | 0.781 | no |
| mixed_ja_en | mixed_ja_en_translate#0 | 25.09 | 41.86 | 1.668x | 0.803 | no |

summary: median_speedup=1.599x (base=25.18, mtp=40.26), weighted_speedup=1.593x (base=25.21, mtp=40.17), mtp_acceptance=0.745

| category | base weighted pred t/s | mtp weighted pred t/s | speedup | mtp draft acc |
| --- | ---: | ---: | ---: | ---: |
| code | 25.33 | 41.72 | 1.647x | 0.789 |
| general_en | 25.18 | 38.27 | 1.520x | 0.687 |
| general_ja | 25.14 | 37.99 | 1.511x | 0.680 |
| mixed_ja_en | 25.07 | 41.53 | 1.656x | 0.792 |
