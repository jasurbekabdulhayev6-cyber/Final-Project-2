# Question 3: Co-Movement and Sub-Group Relationships

**Question:** How strongly do semiconductor companies move together with each other and with the broader market?

## Files in This Question Folder
- Python code: [`q3_analysis.py`](q3_analysis.py)
- Metrics JSON: [`q3_metrics.json`](q3_metrics.json)
- Metrics CSV: [`q3_table.csv`](q3_table.csv)
- Chart 1: [`q3_chart_1_correlations.svg`](q3_chart_1_correlations.svg)
- Chart 2: [`q3_chart_2_subgroups.svg`](q3_chart_2_subgroups.svg)
- Chart 3: [`q3_chart_3_subgroup_paths.svg`](q3_chart_3_subgroup_paths.svg)

## Calculated Metrics
| Metric | Value |
|---|---:|
| `pearson_mcap_logvol` | 0.986678 |
| `spearman_mcap_logvol` | 1.000000 |
| `pearson_mcap_ret` | -0.088455 |
| `mem_group_ret_pct` | 0.670858 |
| `eqp_group_ret_pct` | -0.058250 |

## Chart Colors and Lines Meaning
- **Blue:** Value >= 0 (positive value or upward direction).
- **Red:** Value < 0 (negative value or downward direction).
- **Thick Black Horizontal Line:** Zero (`0.000`) baseline.
- **Light Gray Lines & Area:** Gridlines and inner plotting area on a clean white background.

## One-Sentence Summary
Market size and volume intensity move strongly together (Pearson r = 0.9867, Spearman rho = 1.0000), while daily return correlation with market cap is weak (r = -0.0885).

**Confidence Level:** Medium (cross-sectional panel; full `date x code` daily matrices and 60-day rolling windows would measure crisis-day correlation shifts).
