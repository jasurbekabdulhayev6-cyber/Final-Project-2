# Question 8: Debt Load and Price Volatility

**Question:** Were companies with higher debt ratios more volatile within the sector?

## Files in This Question Folder
- Python code: [`q8_analysis.py`](q8_analysis.py)
- Metrics JSON: [`q8_metrics.json`](q8_metrics.json)
- Metrics CSV: [`q8_table.csv`](q8_table.csv)
- Chart 1: [`q8_chart_1_debt_correlations.svg`](q8_chart_1_debt_correlations.svg)
- Chart 2: [`q8_chart_2_volatility_profile.svg`](q8_chart_2_volatility_profile.svg)

## Calculated Metrics
| Metric | Value |
|---|---:|
| `pearson_debt_volat` | -0.021210 |
| `spearman_debt_volat` | -0.021375 |
| `pearson_debt_roe` | -0.756348 |

## Chart Colors and Lines Meaning
- **Blue:** Value >= 0 (positive value or upward direction).
- **Red:** Value < 0 (negative value or downward direction).
- **Thick Black Horizontal Line:** Zero (`0.000`) baseline.
- **Light Gray Lines & Area:** Gridlines and inner plotting area on a clean white background.

## One-Sentence Summary
Debt/capital load has weak direct correlation with volatility (r = -0.0212) and strong negative correlation with ROE (r = -0.7563).

**Confidence Level:** Medium (uses `proxy_debt_valuation_load` in place of a direct balance-sheet debt ratio column).
