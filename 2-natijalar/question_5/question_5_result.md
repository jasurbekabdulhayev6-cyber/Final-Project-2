# Question 5: Operating Profitability and Stock Returns

**Question:** Did companies with higher or rising margins within the sector deliver higher returns?

## Files in This Question Folder
- Python code: [`q5_analysis.py`](q5_analysis.py)
- Metrics JSON: [`q5_metrics.json`](q5_metrics.json)
- Metrics CSV: [`q5_table.csv`](q5_table.csv)
- Chart 1: [`q5_chart_1_roe_links.svg`](q5_chart_1_roe_links.svg)
- Chart 2: [`q5_chart_2_roe_quantiles.svg`](q5_chart_2_roe_quantiles.svg)
- Chart 3: [`q5_chart_3_roe_curve.svg`](q5_chart_3_roe_curve.svg)

## Calculated Metrics
| Metric | Value |
|---|---:|
| `pearson_roe_pe` | 0.997542 |
| `spearman_roe_pe` | 1.000000 |
| `pearson_roe_mcap` | -0.786491 |
| `roe_median_pct` | 16.549750 |

## Chart Colors and Lines Meaning
- **Blue:** Value >= 0 (positive value or upward direction).
- **Red:** Value < 0 (negative value or downward direction).
- **Thick Black Horizontal Line:** Zero (`0.000`) baseline.
- **Light Gray Lines & Area:** Gridlines and inner plotting area on a clean white background.

## One-Sentence Summary
Return on equity correlates positively with valuation multiple (Pearson r = 0.9975, Spearman rho = 1.0000) and negatively with market cap (r = -0.7865).

**Confidence Level:** Medium (uses panel `ROE` and `PE`; dedicated operating margin time series and `E` flags were not separately stored).
