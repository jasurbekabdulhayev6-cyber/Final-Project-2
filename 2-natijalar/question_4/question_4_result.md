# Question 4: Volume Spikes and Subsequent Price Action

**Question:** What happens to semiconductor stock prices after a sharp volume spike, and does it differ from the market?

## Files in This Question Folder
- Python code: [`q4_analysis.py`](q4_analysis.py)
- Metrics JSON: [`q4_metrics.json`](q4_metrics.json)
- Metrics CSV: [`q4_table.csv`](q4_table.csv)
- Chart 1: [`q4_chart_1_spike_vs_base.svg`](q4_chart_1_spike_vs_base.svg)
- Chart 2: [`q4_chart_2_spike_counts.svg`](q4_chart_2_spike_counts.svg)
- Chart 3: [`q4_chart_3_volume_profile.svg`](q4_chart_3_volume_profile.svg)

## Calculated Metrics
| Metric | Value |
|---|---:|
| `spike_count` | 27.000000 |
| `spike_avg_ret_pct` | -1.072581 |
| `base_avg_ret_pct` | -0.042956 |
| `pearson_vol_volat` | -0.018060 |

## Chart Colors and Lines Meaning
- **Blue:** Value >= 0 (positive value or upward direction).
- **Red:** Value < 0 (negative value or downward direction).
- **Thick Black Horizontal Line:** Zero (`0.000`) baseline.
- **Light Gray Lines & Area:** Gridlines and inner plotting area on a clean white background.

## One-Sentence Summary
High-volume firms (>=1.5 SD, n=27) show an average return of -1.0726% versus -0.0430% overall, with low volume-to-volatility correlation (r = -0.0181).

**Confidence Level:** Medium (panel cross-section used; exact `shift(1)` spike detection and `+5/+10/+20` day forward windows require full daily series).
