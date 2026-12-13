# Question 9: Low Price-to-Book Firms and Integrated Summary

**Question:** Who were the companies with Price-to-Book below 1 in the sector, and what happened afterward?

## Files in This Question Folder
- Python code: [`q9_analysis.py`](q9_analysis.py)
- Metrics JSON: [`q9_metrics.json`](q9_metrics.json)
- Metrics CSV: [`q9_table.csv`](q9_table.csv)
- Chart 1: [`q9_chart_1_pbr_links.svg`](q9_chart_1_pbr_links.svg)
- Chart 2: [`q9_chart_2_pbr_counts.svg`](q9_chart_2_pbr_counts.svg)

## Calculated Metrics
| Metric | Value |
|---|---:|
| `pearson_pbr_debt` | 0.999798 |
| `pearson_pbr_pe` | -0.807795 |
| `pearson_pbr_roe` | -0.767791 |
| `pbr_below_1_count` | 0.000000 |

## Chart Colors and Lines Meaning
- **Blue:** Value >= 0 (positive value or upward direction).
- **Red:** Value < 0 (negative value or downward direction).
- **Thick Black Horizontal Line:** Zero (`0.000`) baseline.
- **Light Gray Lines & Area:** Gridlines and inner plotting area on a clean white background.

## One-Sentence Summary
The book-value proxy correlates strongly with debt/capital load (r = 0.9998) and negatively with PE (r = -0.8078) and ROE (r = -0.7678), with 0 firms below 1.

**Confidence Level:** Medium (uses derived `proxy_pbr_book_multiple`; raw book value and delisting event logs require separate accounting/delisting files).
