| category | prompt | base pred t/s | mtp pred t/s | speedup | mtp draft acc | same output |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| code | code_lru_cache#0 | 33.97 | 77.74 | 2.288x | 0.551 | no |
| code | code_markdown_table#0 | 33.88 | 89.75 | 2.649x | 0.668 | no |
| code | code_merge_intervals#0 | 33.99 | 97.56 | 2.870x | 0.738 | no |
| code | code_topological_sort#0 | 33.97 | 97.12 | 2.859x | 0.734 | no |
| general_en | general_en_explain#0 | 33.73 | 70.16 | 2.080x | 0.480 | no |
| general_en | general_en_plan#0 | 33.95 | 69.85 | 2.057x | 0.478 | no |
| general_ja | general_ja_explain#0 | 33.95 | 67.27 | 1.981x | 0.454 | no |
| general_ja | general_ja_plan#0 | 33.97 | 65.23 | 1.920x | 0.435 | no |
| mixed_ja_en | mixed_ja_en_review#0 | 33.44 | 78.62 | 2.351x | 0.596 | no |
| mixed_ja_en | mixed_ja_en_translate#0 | 33.83 | 86.43 | 2.555x | 0.637 | no |

summary: median_speedup=2.303x (base=33.95, mtp=78.18), weighted_speedup=2.314x (base=33.87, mtp=78.37), mtp_acceptance=0.562

| category | base weighted pred t/s | mtp weighted pred t/s | speedup | mtp draft acc |
| --- | ---: | ---: | ---: | ---: |
| code | 33.95 | 89.78 | 2.644x | 0.665 |
| general_en | 33.84 | 70.01 | 2.069x | 0.479 |
| general_ja | 33.96 | 66.23 | 1.950x | 0.445 |
| mixed_ja_en | 33.64 | 82.34 | 2.448x | 0.616 |
