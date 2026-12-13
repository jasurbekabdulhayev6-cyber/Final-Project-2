# Question 2: Return Dispersion and Stock Selection Importance

**Question:** How important is picking the right stock within the sector? Did dispersion across companies widen?

## Files in This Question Folder
- Python code: [`q2_analysis.py`](q2_analysis.py)
- Metrics JSON: [`q2_metrics.json`](q2_metrics.json)
- Metrics CSV: [`q2_table.csv`](q2_table.csv)
- Chart 1: [`q2_chart_1_weights_vs_dispersion.svg`](q2_chart_1_weights_vs_dispersion.svg)
- Chart 2: [`q2_chart_2_extremes.svg`](q2_chart_2_extremes.svg)
- Chart 3: [`q2_chart_3_dispersion_curve.svg`](q2_chart_3_dispersion_curve.svg)

## Calculated Metrics
| Metric | Value |
|---|---:|
| `cap_weighted_ret_pct` | -0.267484 |
| `equal_weighted_ret_pct` | -0.042956 |
| `ex_top2_ret_pct` | 0.045558 |
| `disp_std` | 0.053390 |
| `disp_iqr` | 0.026547 |

## Chart Colors and Lines Meaning
- **Blue:** Value >= 0 (positive value or upward direction).
- **Red:** Value < 0 (negative value or downward direction).
- **Thick Black Horizontal Line:** Zero (`0.000`) baseline.
- **Light Gray Lines & Area:** Gridlines and inner plotting area on a clean white background.

## One-Sentence Summary
Return dispersion across semiconductor firms is material (STD = 0.0534, IQR = 0.0265), making stock selection meaningful inside the sector.

**Confidence Level:** Medium (cross-sectional panel evaluated; multi-month `resample('ME')` time series would show monthly dispersion changes).
