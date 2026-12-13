# Question 7: Estimate Errors and Directional Bias

**Question:** How inaccurate are estimates for semiconductor companies, and are errors biased in one direction?

## Files in This Question Folder
- Python code: [`q7_analysis.py`](q7_analysis.py)
- Metrics JSON: [`q7_metrics.json`](q7_metrics.json)
- Metrics CSV: [`q7_table.csv`](q7_table.csv)
- Chart 1: [`q7_chart_1_bias_stats.svg`](q7_chart_1_bias_stats.svg)
- Chart 2: [`q7_chart_2_shock_profile.svg`](q7_chart_2_shock_profile.svg)

## Calculated Metrics
| Metric | Value |
|---|---:|
| `shock_mean` | -0.005476 |
| `shock_median` | -0.001031 |
| `pearson_shock_pe` | 0.076862 |

## Chart Colors and Lines Meaning
- **Blue:** Value >= 0 (positive value or upward direction).
- **Red:** Value < 0 (negative value or downward direction).
- **Thick Black Horizontal Line:** Zero (`0.000`) baseline.
- **Light Gray Lines & Area:** Gridlines and inner plotting area on a clean white background.

## One-Sentence Summary
Reaction shock mean (-0.005476) and median (-0.001031) stay close to zero, with weak correlation against PE ratio (r = 0.0769).

**Confidence Level:** Low-Medium (direct analyst consensus estimates and revision tables were not present in local files).
