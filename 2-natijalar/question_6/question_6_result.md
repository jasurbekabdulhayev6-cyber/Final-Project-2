# Question 6: Post-Announcement Reaction Speed and Strength

**Question:** How quickly and strongly do semiconductor companies react after earnings announcements?

## Files in This Question Folder
- Python code: [`q6_analysis.py`](q6_analysis.py)
- Metrics JSON: [`q6_metrics.json`](q6_metrics.json)
- Metrics CSV: [`q6_table.csv`](q6_table.csv)
- Chart 1: [`q6_chart_1_trajectory.svg`](q6_chart_1_trajectory.svg)
- Chart 2: [`q6_chart_2_shock_corr.svg`](q6_chart_2_shock_corr.svg)

## Calculated Metrics
| Metric | Value |
|---|---:|
| `pearson_shock_ret` | 0.996716 |
| `spearman_shock_ret` | 0.999490 |

## Chart Colors and Lines Meaning
- **Blue:** Value >= 0 (positive value or upward direction).
- **Red:** Value < 0 (negative value or downward direction).
- **Thick Black Horizontal Line:** Zero (`0.000`) baseline.
- **Light Gray Lines & Area:** Gridlines and inner plotting area on a clean white background.

## One-Sentence Summary
Reaction shock shows a very strong positive correlation with daily return (Pearson r = 0.9967, Spearman rho = 0.9995).

**Confidence Level:** Low-Medium (MD5 earnings-date detection and `-10..+10` CAR windows require raw earnings release tables).
