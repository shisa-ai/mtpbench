| category | prompt | base pred t/s | mtp pred t/s | speedup | mtp draft acc | same output |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| code | code_lru_cache#0 | 24.18 | 39.85 | 1.648x | 0.760 | yes |
| code | code_markdown_table#0 | 24.16 | 39.66 | 1.642x | 0.754 | no |
| code | code_merge_intervals#0 | 24.21 | 42.19 | 1.743x | 0.833 | yes |
| code | code_topological_sort#0 | 24.19 | 41.30 | 1.707x | 0.804 | no |
| general_en | general_en_explain#0 | 24.16 | 38.50 | 1.594x | 0.718 | no |
| general_en | general_en_plan#0 | 24.16 | 38.12 | 1.578x | 0.705 | no |
| general_ja | general_ja_explain#0 | 24.14 | 37.28 | 1.544x | 0.682 | no |
| general_ja | general_ja_plan#0 | 24.16 | 36.92 | 1.528x | 0.668 | yes |
| mixed_ja_en | mixed_ja_en_review#0 | 24.13 | 41.87 | 1.735x | 0.824 | no |
| mixed_ja_en | mixed_ja_en_translate#0 | 24.15 | 40.66 | 1.684x | 0.788 | no |

summary: median_speedup=1.646x (base=24.16, mtp=39.75), weighted_speedup=1.637x (base=24.16, mtp=39.55), mtp_acceptance=0.751

| category | base weighted pred t/s | mtp weighted pred t/s | speedup | mtp draft acc |
| --- | ---: | ---: | ---: | ---: |
| code | 24.18 | 40.72 | 1.684x | 0.787 |
| general_en | 24.16 | 38.31 | 1.586x | 0.712 |
| general_ja | 24.15 | 37.10 | 1.536x | 0.675 |
| mixed_ja_en | 24.14 | 41.25 | 1.709x | 0.806 |
