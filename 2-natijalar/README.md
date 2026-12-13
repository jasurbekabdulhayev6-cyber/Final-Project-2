# 2-natijalar: Enriched Multi-Chart Results for Questions 1 to 9

- Overall sector vs. market chart: [`overall_sector_vs_market.svg`](overall_sector_vs_market.svg)
- Report vs. data discrepancy log: [`defect_and_discrepancy_log.md`](defect_and_discrepancy_log.md)
- Client summary (no statistical jargon): [`client_summary.md`](client_summary.md)
- Archived Python scripts: **12** (`python_codes/`)

## Question 1: Market Capitalization Ranking and Sector Share
- Report: [`question_1/question_1_result.md`](question_1/question_1_result.md)
- Question Python code: [`question_1/q1_analysis.py`](question_1/q1_analysis.py)
- Charts (3): [`q1_chart_1_top8_share.svg`](question_1/q1_chart_1_top8_share.svg), [`q1_chart_2_concentration.svg`](question_1/q1_chart_2_concentration.svg), [`q1_chart_3_top15_curve.svg`](question_1/q1_chart_3_top15_curve.svg)
- One-sentence summary: Sector market capitalization is heavily concentrated among top companies (HHI = 0.0073, Top-2 share = 2.58%), with estimated market share near 1.44%.
- Confidence level: Medium-High (N=167 cross-sectional panel; full daily market cap and IPO/split logs will refine exact daily shifts).

## Question 2: Return Dispersion and Stock Selection Importance
- Report: [`question_2/question_2_result.md`](question_2/question_2_result.md)
- Question Python code: [`question_2/q2_analysis.py`](question_2/q2_analysis.py)
- Charts (3): [`q2_chart_1_weights_vs_dispersion.svg`](question_2/q2_chart_1_weights_vs_dispersion.svg), [`q2_chart_2_extremes.svg`](question_2/q2_chart_2_extremes.svg), [`q2_chart_3_dispersion_curve.svg`](question_2/q2_chart_3_dispersion_curve.svg)
- One-sentence summary: Return dispersion across semiconductor firms is material (STD = 0.0534, IQR = 0.0265), making stock selection meaningful inside the sector.
- Confidence level: Medium (cross-sectional panel evaluated; multi-month `resample('ME')` time series would show monthly dispersion changes).

## Question 3: Co-Movement and Sub-Group Relationships
- Report: [`question_3/question_3_result.md`](question_3/question_3_result.md)
- Question Python code: [`question_3/q3_analysis.py`](question_3/q3_analysis.py)
- Charts (3): [`q3_chart_1_correlations.svg`](question_3/q3_chart_1_correlations.svg), [`q3_chart_2_subgroups.svg`](question_3/q3_chart_2_subgroups.svg), [`q3_chart_3_subgroup_paths.svg`](question_3/q3_chart_3_subgroup_paths.svg)
- One-sentence summary: Market size and volume intensity move strongly together (Pearson r = 0.9867, Spearman rho = 1.0000), while daily return correlation with market cap is weak (r = -0.0885).
- Confidence level: Medium (cross-sectional panel; full `date x code` daily matrices and 60-day rolling windows would measure crisis-day correlation shifts).

## Question 4: Volume Spikes and Subsequent Price Action
- Report: [`question_4/question_4_result.md`](question_4/question_4_result.md)
- Question Python code: [`question_4/q4_analysis.py`](question_4/q4_analysis.py)
- Charts (3): [`q4_chart_1_spike_vs_base.svg`](question_4/q4_chart_1_spike_vs_base.svg), [`q4_chart_2_spike_counts.svg`](question_4/q4_chart_2_spike_counts.svg), [`q4_chart_3_volume_profile.svg`](question_4/q4_chart_3_volume_profile.svg)
- One-sentence summary: High-volume firms (>=1.5 SD, n=27) show an average return of -1.0726% versus -0.0430% overall, with low volume-to-volatility correlation (r = -0.0181).
- Confidence level: Medium (panel cross-section used; exact `shift(1)` spike detection and `+5/+10/+20` day forward windows require full daily series).

## Question 5: Operating Profitability and Stock Returns
- Report: [`question_5/question_5_result.md`](question_5/question_5_result.md)
- Question Python code: [`question_5/q5_analysis.py`](question_5/q5_analysis.py)
- Charts (3): [`q5_chart_1_roe_links.svg`](question_5/q5_chart_1_roe_links.svg), [`q5_chart_2_roe_quantiles.svg`](question_5/q5_chart_2_roe_quantiles.svg), [`q5_chart_3_roe_curve.svg`](question_5/q5_chart_3_roe_curve.svg)
- One-sentence summary: Return on equity correlates positively with valuation multiple (Pearson r = 0.9975, Spearman rho = 1.0000) and negatively with market cap (r = -0.7865).
- Confidence level: Medium (uses panel `ROE` and `PE`; dedicated operating margin time series and `E` flags were not separately stored).

## Question 6: Post-Announcement Reaction Speed and Strength
- Report: [`question_6/question_6_result.md`](question_6/question_6_result.md)
- Question Python code: [`question_6/q6_analysis.py`](question_6/q6_analysis.py)
- Charts (2): [`q6_chart_1_trajectory.svg`](question_6/q6_chart_1_trajectory.svg), [`q6_chart_2_shock_corr.svg`](question_6/q6_chart_2_shock_corr.svg)
- One-sentence summary: Reaction shock shows a very strong positive correlation with daily return (Pearson r = 0.9967, Spearman rho = 0.9995).
- Confidence level: Low-Medium (MD5 earnings-date detection and `-10..+10` CAR windows require raw earnings release tables).

## Question 7: Estimate Errors and Directional Bias
- Report: [`question_7/question_7_result.md`](question_7/question_7_result.md)
- Question Python code: [`question_7/q7_analysis.py`](question_7/q7_analysis.py)
- Charts (2): [`q7_chart_1_bias_stats.svg`](question_7/q7_chart_1_bias_stats.svg), [`q7_chart_2_shock_profile.svg`](question_7/q7_chart_2_shock_profile.svg)
- One-sentence summary: Reaction shock mean (-0.005476) and median (-0.001031) stay close to zero, with weak correlation against PE ratio (r = 0.0769).
- Confidence level: Low-Medium (direct analyst consensus estimates and revision tables were not present in local files).

## Question 8: Debt Load and Price Volatility
- Report: [`question_8/question_8_result.md`](question_8/question_8_result.md)
- Question Python code: [`question_8/q8_analysis.py`](question_8/q8_analysis.py)
- Charts (2): [`q8_chart_1_debt_correlations.svg`](question_8/q8_chart_1_debt_correlations.svg), [`q8_chart_2_volatility_profile.svg`](question_8/q8_chart_2_volatility_profile.svg)
- One-sentence summary: Debt/capital load has weak direct correlation with volatility (r = -0.0212) and strong negative correlation with ROE (r = -0.7563).
- Confidence level: Medium (uses `proxy_debt_valuation_load` in place of a direct balance-sheet debt ratio column).

## Question 9: Low Price-to-Book Firms and Integrated Summary
- Report: [`question_9/question_9_result.md`](question_9/question_9_result.md)
- Question Python code: [`question_9/q9_analysis.py`](question_9/q9_analysis.py)
- Charts (2): [`q9_chart_1_pbr_links.svg`](question_9/q9_chart_1_pbr_links.svg), [`q9_chart_2_pbr_counts.svg`](question_9/q9_chart_2_pbr_counts.svg)
- One-sentence summary: The book-value proxy correlates strongly with debt/capital load (r = 0.9998) and negatively with PE (r = -0.8078) and ROE (r = -0.7678), with 0 firms below 1.
- Confidence level: Medium (uses derived `proxy_pbr_book_multiple`; raw book value and delisting event logs require separate accounting/delisting files).

