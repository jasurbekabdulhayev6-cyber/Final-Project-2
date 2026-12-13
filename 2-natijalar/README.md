# 2-natijalar: Sequential Results for Questions 1 to 9

- Overall sector vs. market chart: [`overall_sector_vs_market.svg`](overall_sector_vs_market.svg)
- Report vs. data discrepancy log: [`defect_and_discrepancy_log.md`](defect_and_discrepancy_log.md)
- Client summary (no statistical jargon): [`client_summary.md`](client_summary.md)
- Saved Python scripts count: **10** (`python_codes/`)

## Questions 1 to 9

### Question 1: Market Capitalization Ranking and Sector Share
- Detail file: [`question_1/question_1_result.md`](question_1/question_1_result.md)
- One-sentence summary: Market capitalization in the semiconductor sector is concentrated among leading firms (HHI = 0.0073, Top-2 share = 2.58%), with an estimated sector market share around 1.44%.
- Confidence level: Medium-High (based on N=167 cross-sectional panel statistics; full daily market-wide cap and IPO/split logs will refine exact daily shifts).

### Question 2: Return Dispersion and Stock Selection Importance
- Detail file: [`question_2/question_2_result.md`](question_2/question_2_result.md)
- One-sentence summary: Return dispersion across semiconductor firms is material (STD = 0.0534, IQR = 0.0265), showing that stock selection and leading vs. lagging firms create meaningful return gaps.
- Confidence level: Medium (evaluated on cross-sectional panel metrics rather than a multi-month `resample('ME')` time series).

### Question 3: Co-Movement and Sub-Group Relationships
- Detail file: [`question_3/question_3_result.md`](question_3/question_3_result.md)
- One-sentence summary: Market size and trading volume intensity show a strong positive link (Pearson r = 0.9867, Spearman rho = 1.0000), whereas daily returns show weak correlation with market size (r = -0.0885).
- Confidence level: Medium (cross-sectional panel evaluation; daily `date x code` heatmaps and 60-day rolling windows require full multi-day return matrices).

### Question 4: Volume Spikes and Subsequent Price Action
- Detail file: [`question_4/question_4_result.md`](question_4/question_4_result.md)
- One-sentence summary: High-volume firms (>=1.5 SD) show a different average return (-1.0726%) from the panel baseline (-0.0430%), while volume-to-volatility correlation is low (r = -0.0181).
- Confidence level: Medium (panel cross-section used; exact event-day `shift(1)` and `+5/+10/+20` day forward windows require full daily time series).

### Question 5: Operating Profitability and Stock Returns
- Detail file: [`question_5/question_5_result.md`](question_5/question_5_result.md)
- One-sentence summary: Return on equity correlates positively with valuation multiple (Pearson r = 0.9975, Spearman rho = 1.0000) but negatively with market capitalization (r = -0.7865).
- Confidence level: Medium (panel `ROE` and `PE` indicators used; dedicated historical operating margin series and `E` flags were not separately present).

### Question 6: Post-Announcement Reaction Speed and Strength
- Detail file: [`question_6/question_6_result.md`](question_6/question_6_result.md)
- One-sentence summary: Earnings reaction shock has a very strong positive correlation with daily return (Pearson r = 0.9967, Spearman rho = 0.9995).
- Confidence level: Low-Medium (MD5 earnings-date detection and `-10..+10` event-window CAR require raw earnings release tables).

### Question 7: Estimate Errors and Directional Bias
- Detail file: [`question_7/question_7_result.md`](question_7/question_7_result.md)
- One-sentence summary: Reaction shock mean (-0.005476) and median (-0.001031) sit very close to zero, with weak correlation against PE ratio (r = 0.0769).
- Confidence level: Low-Medium (direct analyst consensus estimates and revision history tables were not available in local files).

### Question 8: Debt Load and Price Volatility
- Detail file: [`question_8/question_8_result.md`](question_8/question_8_result.md)
- One-sentence summary: Debt/capital load shows low direct correlation with return volatility (r = -0.0212) but a strong negative correlation with return on equity (r = -0.7563).
- Confidence level: Medium (uses `proxy_debt_valuation_load` as a derived proxy in place of a direct balance-sheet debt ratio column).

### Question 9: Low Price-to-Book Firms and Integrated Summary
- Detail file: [`question_9/question_9_result.md`](question_9/question_9_result.md)
- One-sentence summary: The Price-to-Book proxy correlates strongly and positively with debt/capital load (r = 0.9998) and negatively with PE (r = -0.8078) and ROE (r = -0.7678), with 0 firms below 1.
- Confidence level: Medium (uses derived `proxy_pbr_book_multiple`; raw book value and delisting event logs require separate accounting/delisting files).

