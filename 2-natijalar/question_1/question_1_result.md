# Question 1: Market Capitalization Ranking and Sector Share

**Question:** Did rankings change among semiconductor companies, and how did the sector's share of the market change?

## Files in This Question Folder
- Python code: [`q1_analysis.py`](q1_analysis.py)
- Metrics JSON: [`q1_metrics.json`](q1_metrics.json)
- Metrics CSV: [`q1_table.csv`](q1_table.csv)
- Chart 1: [`q1_chart_1_top8_share.svg`](q1_chart_1_top8_share.svg)
- Chart 2: [`q1_chart_2_concentration.svg`](q1_chart_2_concentration.svg)
- Chart 3: [`q1_chart_3_top15_curve.svg`](q1_chart_3_top15_curve.svg)

## Calculated Metrics
| Metric | Value |
|---|---:|
| `hhi` | 0.007350 |
| `top2_share_pct` | 2.584166 |
| `top5_share_pct` | 6.361915 |
| `est_sector_share_pct` | 1.438861 |

## Chart Colors and Lines Meaning
- **Blue:** Value >= 0 (positive value or upward direction).
- **Red:** Value < 0 (negative value or downward direction).
- **Thick Black Horizontal Line:** Zero (`0.000`) baseline.
- **Light Gray Lines & Area:** Gridlines and inner plotting area on a clean white background.

## One-Sentence Summary
Sector market capitalization is heavily concentrated among top companies (HHI = 0.0073, Top-2 share = 2.58%), with estimated market share near 1.44%.

**Confidence Level:** Medium-High (N=167 cross-sectional panel; full daily market cap and IPO/split logs will refine exact daily shifts).
