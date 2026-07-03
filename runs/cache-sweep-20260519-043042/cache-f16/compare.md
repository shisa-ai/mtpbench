| category | prompt | base pred t/s | mtp pred t/s | speedup | mtp draft acc | same output |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| code | code_lru_cache#0 | 25.19 | 41.37 | 1.642x | 0.784 | no |
| code | code_markdown_table#0 | 25.19 | 39.18 | 1.555x | 0.717 | no |
| code | code_merge_intervals#0 | 25.53 | 43.69 | 1.711x | 0.852 | yes |
| code | code_topological_sort#0 | 25.29 | 42.28 | 1.672x | 0.810 | no |
| general_en | general_en_explain#0 | 25.16 | 38.92 | 1.547x | 0.713 | no |
| general_en | general_en_plan#0 | 25.18 | 37.37 | 1.484x | 0.663 | no |
| general_ja | general_ja_explain#0 | 25.11 | 38.42 | 1.530x | 0.697 | no |
| general_ja | general_ja_plan#0 | 25.14 | 37.35 | 1.486x | 0.663 | no |
| mixed_ja_en | mixed_ja_en_review#0 | 25.06 | 41.11 | 1.641x | 0.781 | no |
| mixed_ja_en | mixed_ja_en_translate#0 | 25.08 | 41.76 | 1.665x | 0.803 | no |

summary: median_speedup=1.595x (base=25.17, mtp=40.15), weighted_speedup=1.589x (base=25.19, mtp=40.04), mtp_acceptance=0.745

| category | base weighted pred t/s | mtp weighted pred t/s | speedup | mtp draft acc |
| --- | ---: | ---: | ---: | ---: |
| code | 25.30 | 41.56 | 1.643x | 0.789 |
| general_en | 25.17 | 38.13 | 1.515x | 0.687 |
| general_ja | 25.12 | 37.88 | 1.508x | 0.680 |
| mixed_ja_en | 25.07 | 41.43 | 1.653x | 0.792 |
