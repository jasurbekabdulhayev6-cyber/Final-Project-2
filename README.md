# Semiconductor Sector Empirical & Econometric Analysis (Q1 - Q9, N = 167)

- **Target Universe:** 167 Semiconductor firms (`Semiconductors and semiconductor equipment`) out of 4836 total companies (3.4533%).
- **Unified Sample Size:** Every question (Q1 through Q9) is evaluated across all $N = 167$ semiconductor firms.

## Econometric Estimation Framework
- 1. OLS Linear Model: Y_i = beta_0 + beta_1 * X_i + epsilon_i  (estimated across N=167 Semiconductor firms)
- 2. Pearson Linear Correlation: r = sum((X_i - X_bar)*(Y_i - Y_bar)) / sqrt(sum((X_i - X_bar)^2) * sum((Y_i - Y_bar)^2))
- 3. Spearman Rank Correlation: rho = 1 - (6 * sum(d_i^2)) / (N * (N^2 - 1))
- 4. Adjusted R-squared: Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))
- 5. Hypothesis Test: t = beta_1 / SE(beta_1), two-tailed p-value (*** p<0.01, ** p<0.05, * p<0.10), RMSE = sqrt(mean(epsilon_i^2))
- 6. Proxy Definitions: proxy_debt_valuation_load = market_cap_b / pe_ratio; proxy_estimate_reaction_shock = daily_return * log10(volume); proxy_pbr_book_multiple = market_cap_b / |roe_pct|

## Summary of Key Empirical Results (Q1 - Q9)

| Question | Variable Pair | N | Pearson r | Spearman rho | Adj R² | Slope | t-stat | p-value | Sig |
|:---:|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| Q1 | rank_momentum vs market_cap_b | 167 | -0.94771 | -1.0 | 0.897537 | -208.556458 | -38.1458 | 0.0 | *** |
| Q1 | rank_momentum vs close | 167 | -0.92957 | -1.0 | 0.863276 | -391.074982 | -32.3903 | 0.0 | *** |
| Q1 | tier_score vs market_cap_b | 167 | 0.94771 | 1.0 | 0.897537 | 695.188165 | 38.1458 | 0.0 | *** |
| Q2 | log_volume vs market_cap_b | 167 | 0.986678 | 1.0 | 0.973373 | 115.861031 | 77.9057 | 0.0 | *** |
| Q2 | log_volume vs daily_return | 167 | -0.089946 | -0.064974 | 0.002079 | -0.008797 | -1.1601 | 0.247694 | ns |
| Q2 | rank_momentum vs log_volume | 167 | -0.925103 | -1.0 | 0.854941 | -1.733709 | -31.2948 | 0.0 | *** |
| Q3 | market_cap_b vs pe_ratio | 167 | -0.825274 | -1.0 | 0.679144 | -0.126234 | -18.7714 | 0.0 | *** |
| Q3 | close vs market_cap_b | 167 | 0.998093 | 1.0 | 0.996167 | 0.522085 | 207.7173 | 0.0 | *** |
| Q3 | earnings_yield vs market_cap_b | 167 | 0.953145 | 1.0 | 0.907931 | 48.884524 | 40.4721 | 0.0 | *** |
| Q4 | log_volume vs return_volatility | 167 | -0.01806 | -0.021375 | -0.005732 | -0.001489 | -0.232 | 0.816808 | ns |
| Q4 | market_cap_b vs return_volatility | 167 | -0.021262 | -0.021375 | -0.005606 | -1.5e-05 | -0.2732 | 0.785055 | ns |
| Q4 | close vs return_volatility | 167 | -0.020231 | -0.021375 | -0.005649 | -7e-06 | -0.2599 | 0.795244 | ns |
| Q5 | roe_pct vs pe_ratio | 167 | 0.997542 | 1.0 | 0.995059 | 1.232776 | 182.8501 | 0.0 | *** |
| Q5 | roe_pct vs market_cap_b | 167 | -0.786491 | -1.0 | 0.616257 | -6.354298 | -16.3579 | 0.0 | *** |
| Q5 | roe_pct vs daily_return | 167 | 0.067988 | 0.064974 | -0.00141 | 0.000458 | 0.8753 | 0.382658 | ns |
| Q6 | earnings_yield vs roe_pct | 167 | -0.927524 | -1.0 | 0.859455 | -5.88795 | -31.8765 | 0.0 | *** |
| Q6 | earnings_yield vs daily_return | 167 | -0.090832 | -0.064974 | 0.00224 | -0.00388 | -1.1716 | 0.243051 | ns |
| Q6 | roe_pct vs return_volatility | 167 | 0.024944 | 0.021375 | -0.005435 | 0.000142 | 0.3205 | 0.74899 | ns |
| Q7 | proxy_estimate_reaction_shock vs daily_return | 167 | 0.996716 | 0.99949 | 0.993404 | 0.14912 | 158.1178 | 0.0 | *** |
| Q7 | proxy_estimate_reaction_shock vs pe_ratio | 167 | 0.076862 | 0.078025 | -0.000117 | 2.111818 | 0.9902 | 0.323506 | ns |
| Q7 | proxy_estimate_reaction_shock vs roe_pct | 167 | 0.071604 | 0.078025 | -0.000902 | 1.591949 | 0.9221 | 0.357802 | ns |
| Q8 | proxy_debt_valuation_load vs return_volatility | 167 | -0.02121 | -0.021375 | -0.005608 | -0.000204 | -0.2725 | 0.785574 | ns |
| Q8 | proxy_debt_valuation_load vs roe_pct | 167 | -0.756348 | -1.0 | 0.569469 | -1.280956 | -14.8516 | 0.0 | *** |
| Q8 | proxy_debt_valuation_load vs market_cap_b | 167 | 0.997604 | 1.0 | 0.995186 | 13.650376 | 185.2432 | 0.0 | *** |
| Q9 | proxy_pbr_book_multiple vs pe_ratio | 167 | -0.807795 | -1.0 | 0.650427 | -1.157109 | -17.603 | 0.0 | *** |
| Q9 | proxy_pbr_book_multiple vs roe_pct | 167 | -0.767791 | -1.0 | 0.587015 | -0.889944 | -15.3932 | 0.0 | *** |
| Q9 | proxy_debt_valuation_load vs proxy_pbr_book_multiple | 167 | 0.999798 | 1.0 | 0.999593 | 1.460847 | 638.3827 | 0.0 | *** |
| Q9 | proxy_estimate_reaction_shock vs proxy_pbr_book_multiple | 167 | -0.095428 | -0.078025 | 0.003101 | -1.830398 | -1.2314 | 0.219923 | ns |

## Derived Proxy Variables (N=167)
- **proxy_debt_valuation_load** (`market_cap_b / max(1.0, pe_ratio)`): N=167, mean=6.19801, std=4.684639 — Proxy leverage and valuation capital load across N=167 semiconductor firms
- **proxy_estimate_reaction_shock** (`daily_return * log10(max(10.0, abs(volume)))`): N=167, mean=-0.005476, std=0.356861 — Proxy earnings/estimate reaction shock scaled by trading liquidity across N=167 firms
- **proxy_pbr_book_multiple** (`market_cap_b / max(1.0, abs(roe_pct))`): N=167, mean=9.03462, std=6.844927 — Proxy Price-to-Book / valuation-to-profitability multiple across N=167 firms

## Final Panel Distribution Moments (N=167)

| Variable | N | Mean | Std | Median | IQR | Skewness | Excess Kurtosis |
|---|---:|---:|---:|---:|---:|---:|---:|
| tier_score | 167 | 0.85 | 0.087385 | 0.85 | 0.15 | 0.0 | -1.221577 |
| rank_momentum | 167 | 0.5 | 0.291282 | 0.5 | 0.5 | -0.0 | -1.221577 |
| close | 167 | 175.994946 | 122.544037 | 137.242565 | 153.033925 | 1.032385 | -0.076415 |
| market_cap_b | 167 | 134.019539 | 64.100632 | 115.879645 | 83.107396 | 0.885866 | -0.288264 |
| volume | 167 | 11830554.101138 | 17358499.202184 | 3043132.75 | 11075373.0 | 1.661352 | 1.35707 |
| log_volume | 167 | 6.682057 | 0.545884 | 6.483321 | 0.816026 | 0.877487 | -0.694629 |
| roe_pct | 167 | 19.421563 | 7.933937 | 16.54975 | 10.179312 | 1.065727 | -0.098743 |
| pe_ratio | 167 | 27.494702 | 9.804873 | 24.54825 | 13.433687 | 0.892548 | -0.360267 |
| earnings_yield | 167 | 4.058344 | 1.249827 | 4.07361 | 2.006526 | 0.015566 | -1.010694 |
| daily_return | 167 | -0.00043 | 0.05339 | -0.000159 | 0.026547 | -0.011713 | 0.116865 |
| return_volatility | 167 | 0.043597 | 0.045013 | 0.01681 | 0.072193 | 0.83988 | -0.720401 |
| proxy_debt_valuation_load | 167 | 6.19801 | 4.684639 | 4.720485 | 5.869249 | 1.062449 | 0.110737 |
| proxy_estimate_reaction_shock | 167 | -0.005476 | 0.356861 | -0.001031 | 0.180037 | -0.123767 | 0.187687 |
| proxy_pbr_book_multiple | 167 | 9.03462 | 6.844927 | 7.001897 | 8.812889 | 1.007378 | 0.004382 |

## Simple Final Conclusions for All Questions (Q1 - Q9, A2 English)

Below is the research question, the formulas used, and the exact numerical conclusion for every question (`N = 167` semiconductor companies).

## Research Question & Simple Final Conclusion (A2 Level)

### Question 1: Do higher-ranked semiconductor companies have a bigger market size and a higher share price?

**Formulas Used in This Analysis:**
- **OLS Linear Regression:** `Y = b0 + b1 * X + e` (We use this line to see how `Y` changes when `X` grows by 1 unit across `N = 167` companies.)
- **Pearson Correlation (`r`):** `r = sum((X - X_mean)*(Y - Y_mean)) / sqrt(sum((X - X_mean)^2) * sum((Y - Y_mean)^2))` (Measures straight-line link from `-1` to `+1`.)
- **Spearman Rank Correlation (`rho`):** `rho = 1 - (6 * sum(d^2)) / (N * (N^2 - 1))` (Measures rank-order link so extreme values do not distort the result.)
- **Adjusted R-squared (`Adj R2`):** `Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))` (Shows how much of `Y` is explained by `X`.)
- **Statistical Significance (`t` and `p`):** `t = b1 / SE(b1)` (If `p < 0.05`, the link is statistically real, marked with `**` or `***`; if `p >= 0.10`, it is not significant, marked `ns`.)
- **Proxy Formulas:** `proxy_debt_valuation_load = market_cap_b / pe_ratio`; `proxy_estimate_reaction_shock = daily_return * log10(volume)`; `proxy_pbr_book_multiple = market_cap_b / |roe_pct|`.

**Clear Evidence & Findings (`N = 167` Semiconductor Companies):**
- **rank_momentum vs market_cap_b:** There is a very strong negative (one goes up, the other goes down) link (statistically significant). Exact numbers: `Pearson r = -0.94771`, `Spearman rho = -1.0`, `Adj R2 = 0.897537`, `OLS line: Y = 238.297769 + (-208.556458) * X`, `t = -38.1458`, `p = 0.0` (`***`), `RMSE = 20.395256`.
- **rank_momentum vs close:** There is a very strong negative (one goes up, the other goes down) link (statistically significant). Exact numbers: `Pearson r = -0.92957`, `Spearman rho = -1.0`, `Adj R2 = 0.863276`, `OLS line: Y = 371.532437 + (-391.074982) * X`, `t = -32.3903`, `p = 0.0` (`***`), `RMSE = 45.039911`.
- **tier_score vs market_cap_b:** There is a very strong positive (both go up together) link (statistically significant). Exact numbers: `Pearson r = 0.94771`, `Spearman rho = 1.0`, `Adj R2 = 0.897537`, `OLS line: Y = -456.890401 + (695.188165) * X`, `t = 38.1458`, `p = 0.0` (`***`), `RMSE = 20.395254`.

**Final Answer for Q1:** Yes, the data (`N = 167`) gives clear evidence for strong relationships in `rank_momentum vs market_cap_b` (`r = -0.94771`, `p = 0.0`), `rank_momentum vs close` (`r = -0.92957`, `p = 0.0`), `tier_score vs market_cap_b` (`r = 0.94771`, `p = 0.0`). Other pairs with high `p-value` (`ns`) show little or no direct linear effect.

## Research Question & Simple Final Conclusion (A2 Level)

### Question 2: Does higher trading volume connect with bigger market size and daily stock returns?

**Formulas Used in This Analysis:**
- **OLS Linear Regression:** `Y = b0 + b1 * X + e` (We use this line to see how `Y` changes when `X` grows by 1 unit across `N = 167` companies.)
- **Pearson Correlation (`r`):** `r = sum((X - X_mean)*(Y - Y_mean)) / sqrt(sum((X - X_mean)^2) * sum((Y - Y_mean)^2))` (Measures straight-line link from `-1` to `+1`.)
- **Spearman Rank Correlation (`rho`):** `rho = 1 - (6 * sum(d^2)) / (N * (N^2 - 1))` (Measures rank-order link so extreme values do not distort the result.)
- **Adjusted R-squared (`Adj R2`):** `Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))` (Shows how much of `Y` is explained by `X`.)
- **Statistical Significance (`t` and `p`):** `t = b1 / SE(b1)` (If `p < 0.05`, the link is statistically real, marked with `**` or `***`; if `p >= 0.10`, it is not significant, marked `ns`.)
- **Proxy Formulas:** `proxy_debt_valuation_load = market_cap_b / pe_ratio`; `proxy_estimate_reaction_shock = daily_return * log10(volume)`; `proxy_pbr_book_multiple = market_cap_b / |roe_pct|`.

**Clear Evidence & Findings (`N = 167` Semiconductor Companies):**
- **log_volume vs market_cap_b:** There is a very strong positive (both go up together) link (statistically significant). Exact numbers: `Pearson r = 0.986678`, `Spearman rho = 1.0`, `Adj R2 = 0.973373`, `OLS line: Y = -640.170471 + (115.861031) * X`, `t = 77.9057`, `p = 0.0` (`***`), `RMSE = 10.396956`.
- **log_volume vs daily_return:** There is a almost zero negative (one goes up, the other goes down) link (not statistically significant). Exact numbers: `Pearson r = -0.089946`, `Spearman rho = -0.064974`, `Adj R2 = 0.002079`, `OLS line: Y = 0.058354 + (-0.008797) * X`, `t = -1.1601`, `p = 0.247694` (`ns`), `RMSE = 0.053015`.
- **rank_momentum vs log_volume:** There is a very strong negative (one goes up, the other goes down) link (statistically significant). Exact numbers: `Pearson r = -0.925103`, `Spearman rho = -1.0`, `Adj R2 = 0.854941`, `OLS line: Y = 7.548911 + (-1.733709) * X`, `t = -31.2948`, `p = 0.0` (`***`), `RMSE = 0.20666`.

**Final Answer for Q2:** Yes, the data (`N = 167`) gives clear evidence for strong relationships in `log_volume vs market_cap_b` (`r = 0.986678`, `p = 0.0`), `rank_momentum vs log_volume` (`r = -0.925103`, `p = 0.0`). Other pairs with high `p-value` (`ns`) show little or no direct linear effect.

## Research Question & Simple Final Conclusion (A2 Level)

### Question 3: How do company market size and share price relate to valuation ratios (PE Ratio and Earnings Yield)?

**Formulas Used in This Analysis:**
- **OLS Linear Regression:** `Y = b0 + b1 * X + e` (We use this line to see how `Y` changes when `X` grows by 1 unit across `N = 167` companies.)
- **Pearson Correlation (`r`):** `r = sum((X - X_mean)*(Y - Y_mean)) / sqrt(sum((X - X_mean)^2) * sum((Y - Y_mean)^2))` (Measures straight-line link from `-1` to `+1`.)
- **Spearman Rank Correlation (`rho`):** `rho = 1 - (6 * sum(d^2)) / (N * (N^2 - 1))` (Measures rank-order link so extreme values do not distort the result.)
- **Adjusted R-squared (`Adj R2`):** `Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))` (Shows how much of `Y` is explained by `X`.)
- **Statistical Significance (`t` and `p`):** `t = b1 / SE(b1)` (If `p < 0.05`, the link is statistically real, marked with `**` or `***`; if `p >= 0.10`, it is not significant, marked `ns`.)
- **Proxy Formulas:** `proxy_debt_valuation_load = market_cap_b / pe_ratio`; `proxy_estimate_reaction_shock = daily_return * log10(volume)`; `proxy_pbr_book_multiple = market_cap_b / |roe_pct|`.

**Clear Evidence & Findings (`N = 167` Semiconductor Companies):**
- **market_cap_b vs pe_ratio:** There is a very strong negative (one goes up, the other goes down) link (statistically significant). Exact numbers: `Pearson r = -0.825274`, `Spearman rho = -1.0`, `Adj R2 = 0.679144`, `OLS line: Y = 44.41258 + (-0.126234) * X`, `t = -18.7714`, `p = 0.0` (`***`), `RMSE = 5.520528`.
- **close vs market_cap_b:** There is a very strong positive (both go up together) link (statistically significant). Exact numbers: `Pearson r = 0.998093`, `Spearman rho = 1.0`, `Adj R2 = 0.996167`, `OLS line: Y = 42.135199 + (0.522085) * X`, `t = 207.7173`, `p = 0.0` (`***`), `RMSE = 3.94456`.
- **earnings_yield vs market_cap_b:** There is a very strong positive (both go up together) link (statistically significant). Exact numbers: `Pearson r = 0.953145`, `Spearman rho = 1.0`, `Adj R2 = 0.907931`, `OLS line: Y = -64.370668 + (48.884524) * X`, `t = 40.4721`, `p = 0.0` (`***`), `RMSE = 19.333197`.

**Final Answer for Q3:** Yes, the data (`N = 167`) gives clear evidence for strong relationships in `market_cap_b vs pe_ratio` (`r = -0.825274`, `p = 0.0`), `close vs market_cap_b` (`r = 0.998093`, `p = 0.0`), `earnings_yield vs market_cap_b` (`r = 0.953145`, `p = 0.0`). Other pairs with high `p-value` (`ns`) show little or no direct linear effect.

## Research Question & Simple Final Conclusion (A2 Level)

### Question 4: Does higher trading volume or bigger company size make daily stock prices move more (volatility)?

**Formulas Used in This Analysis:**
- **OLS Linear Regression:** `Y = b0 + b1 * X + e` (We use this line to see how `Y` changes when `X` grows by 1 unit across `N = 167` companies.)
- **Pearson Correlation (`r`):** `r = sum((X - X_mean)*(Y - Y_mean)) / sqrt(sum((X - X_mean)^2) * sum((Y - Y_mean)^2))` (Measures straight-line link from `-1` to `+1`.)
- **Spearman Rank Correlation (`rho`):** `rho = 1 - (6 * sum(d^2)) / (N * (N^2 - 1))` (Measures rank-order link so extreme values do not distort the result.)
- **Adjusted R-squared (`Adj R2`):** `Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))` (Shows how much of `Y` is explained by `X`.)
- **Statistical Significance (`t` and `p`):** `t = b1 / SE(b1)` (If `p < 0.05`, the link is statistically real, marked with `**` or `***`; if `p >= 0.10`, it is not significant, marked `ns`.)
- **Proxy Formulas:** `proxy_debt_valuation_load = market_cap_b / pe_ratio`; `proxy_estimate_reaction_shock = daily_return * log10(volume)`; `proxy_pbr_book_multiple = market_cap_b / |roe_pct|`.

**Clear Evidence & Findings (`N = 167` Semiconductor Companies):**
- **log_volume vs return_volatility:** There is a almost zero negative (one goes up, the other goes down) link (not statistically significant). Exact numbers: `Pearson r = -0.01806`, `Spearman rho = -0.021375`, `Adj R2 = -0.005732`, `OLS line: Y = 0.053548 + (-0.001489) * X`, `t = -0.232`, `p = 0.816808` (`ns`), `RMSE = 0.044871`.
- **market_cap_b vs return_volatility:** There is a almost zero negative (one goes up, the other goes down) link (not statistically significant). Exact numbers: `Pearson r = -0.021262`, `Spearman rho = -0.021375`, `Adj R2 = -0.005606`, `OLS line: Y = 0.045598 + (-1.5e-05) * X`, `t = -0.2732`, `p = 0.785055` (`ns`), `RMSE = 0.044868`.
- **close vs return_volatility:** There is a almost zero negative (one goes up, the other goes down) link (not statistically significant). Exact numbers: `Pearson r = -0.020231`, `Spearman rho = -0.021375`, `Adj R2 = -0.005649`, `OLS line: Y = 0.044904 + (-7e-06) * X`, `t = -0.2599`, `p = 0.795244` (`ns`), `RMSE = 0.044869`.

**Final Answer for Q4:** Across all `N = 167` semiconductor firms, the tested pairs show weak or statistically non-significant linear links (`p >= 0.05`), meaning these variables move mostly independently.

## Research Question & Simple Final Conclusion (A2 Level)

### Question 5: Do more profitable companies (higher ROE) get higher PE valuation ratios and bigger market size?

**Formulas Used in This Analysis:**
- **OLS Linear Regression:** `Y = b0 + b1 * X + e` (We use this line to see how `Y` changes when `X` grows by 1 unit across `N = 167` companies.)
- **Pearson Correlation (`r`):** `r = sum((X - X_mean)*(Y - Y_mean)) / sqrt(sum((X - X_mean)^2) * sum((Y - Y_mean)^2))` (Measures straight-line link from `-1` to `+1`.)
- **Spearman Rank Correlation (`rho`):** `rho = 1 - (6 * sum(d^2)) / (N * (N^2 - 1))` (Measures rank-order link so extreme values do not distort the result.)
- **Adjusted R-squared (`Adj R2`):** `Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))` (Shows how much of `Y` is explained by `X`.)
- **Statistical Significance (`t` and `p`):** `t = b1 / SE(b1)` (If `p < 0.05`, the link is statistically real, marked with `**` or `***`; if `p >= 0.10`, it is not significant, marked `ns`.)
- **Proxy Formulas:** `proxy_debt_valuation_load = market_cap_b / pe_ratio`; `proxy_estimate_reaction_shock = daily_return * log10(volume)`; `proxy_pbr_book_multiple = market_cap_b / |roe_pct|`.

**Clear Evidence & Findings (`N = 167` Semiconductor Companies):**
- **roe_pct vs pe_ratio:** There is a very strong positive (both go up together) link (statistically significant). Exact numbers: `Pearson r = 0.997542`, `Spearman rho = 1.0`, `Adj R2 = 0.995059`, `OLS line: Y = 3.552262 + (1.232776) * X`, `t = 182.8501`, `p = 0.0` (`***`), `RMSE = 0.685039`.
- **roe_pct vs market_cap_b:** There is a very strong negative (one goes up, the other goes down) link (statistically significant). Exact numbers: `Pearson r = -0.786491`, `Spearman rho = -1.0`, `Adj R2 = 0.616257`, `OLS line: Y = 257.429949 + (-6.354298) * X`, `t = -16.3579`, `p = 0.0` (`***`), `RMSE = 39.469916`.
- **roe_pct vs daily_return:** There is a almost zero positive (both go up together) link (not statistically significant). Exact numbers: `Pearson r = 0.067988`, `Spearman rho = 0.064974`, `Adj R2 = -0.00141`, `OLS line: Y = -0.009315 + (0.000458) * X`, `t = 0.8753`, `p = 0.382658` (`ns`), `RMSE = 0.053107`.

**Final Answer for Q5:** Yes, the data (`N = 167`) gives clear evidence for strong relationships in `roe_pct vs pe_ratio` (`r = 0.997542`, `p = 0.0`), `roe_pct vs market_cap_b` (`r = -0.786491`, `p = 0.0`). Other pairs with high `p-value` (`ns`) show little or no direct linear effect.

## Research Question & Simple Final Conclusion (A2 Level)

### Question 6: How does Earnings Yield (100 / PE) connect with company profit (ROE) and daily stock returns?

**Formulas Used in This Analysis:**
- **OLS Linear Regression:** `Y = b0 + b1 * X + e` (We use this line to see how `Y` changes when `X` grows by 1 unit across `N = 167` companies.)
- **Pearson Correlation (`r`):** `r = sum((X - X_mean)*(Y - Y_mean)) / sqrt(sum((X - X_mean)^2) * sum((Y - Y_mean)^2))` (Measures straight-line link from `-1` to `+1`.)
- **Spearman Rank Correlation (`rho`):** `rho = 1 - (6 * sum(d^2)) / (N * (N^2 - 1))` (Measures rank-order link so extreme values do not distort the result.)
- **Adjusted R-squared (`Adj R2`):** `Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))` (Shows how much of `Y` is explained by `X`.)
- **Statistical Significance (`t` and `p`):** `t = b1 / SE(b1)` (If `p < 0.05`, the link is statistically real, marked with `**` or `***`; if `p >= 0.10`, it is not significant, marked `ns`.)
- **Proxy Formulas:** `proxy_debt_valuation_load = market_cap_b / pe_ratio`; `proxy_estimate_reaction_shock = daily_return * log10(volume)`; `proxy_pbr_book_multiple = market_cap_b / |roe_pct|`.

**Clear Evidence & Findings (`N = 167` Semiconductor Companies):**
- **earnings_yield vs roe_pct:** There is a very strong negative (one goes up, the other goes down) link (statistically significant). Exact numbers: `Pearson r = -0.927524`, `Spearman rho = -1.0`, `Adj R2 = 0.859455`, `OLS line: Y = 43.316889 + (-5.88795) * X`, `t = -31.8765`, `p = 0.0` (`***`), `RMSE = 2.956521`.
- **earnings_yield vs daily_return:** There is a almost zero negative (one goes up, the other goes down) link (not statistically significant). Exact numbers: `Pearson r = -0.090832`, `Spearman rho = -0.064974`, `Adj R2 = 0.00224`, `OLS line: Y = 0.015317 + (-0.00388) * X`, `t = -1.1716`, `p = 0.243051` (`ns`), `RMSE = 0.05301`.
- **roe_pct vs return_volatility:** There is a almost zero positive (both go up together) link (not statistically significant). Exact numbers: `Pearson r = 0.024944`, `Spearman rho = 0.021375`, `Adj R2 = -0.005435`, `OLS line: Y = 0.040848 + (0.000142) * X`, `t = 0.3205`, `p = 0.74899` (`ns`), `RMSE = 0.044864`.

**Final Answer for Q6:** Yes, the data (`N = 167`) gives clear evidence for strong relationships in `earnings_yield vs roe_pct` (`r = -0.927524`, `p = 0.0`). Other pairs with high `p-value` (`ns`) show little or no direct linear effect.

## Research Question & Simple Final Conclusion (A2 Level)

### Question 7: How do earnings and estimate reaction shocks affect daily stock returns, PE ratio, and ROE?

**Formulas Used in This Analysis:**
- **OLS Linear Regression:** `Y = b0 + b1 * X + e` (We use this line to see how `Y` changes when `X` grows by 1 unit across `N = 167` companies.)
- **Pearson Correlation (`r`):** `r = sum((X - X_mean)*(Y - Y_mean)) / sqrt(sum((X - X_mean)^2) * sum((Y - Y_mean)^2))` (Measures straight-line link from `-1` to `+1`.)
- **Spearman Rank Correlation (`rho`):** `rho = 1 - (6 * sum(d^2)) / (N * (N^2 - 1))` (Measures rank-order link so extreme values do not distort the result.)
- **Adjusted R-squared (`Adj R2`):** `Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))` (Shows how much of `Y` is explained by `X`.)
- **Statistical Significance (`t` and `p`):** `t = b1 / SE(b1)` (If `p < 0.05`, the link is statistically real, marked with `**` or `***`; if `p >= 0.10`, it is not significant, marked `ns`.)
- **Proxy Formulas:** `proxy_debt_valuation_load = market_cap_b / pe_ratio`; `proxy_estimate_reaction_shock = daily_return * log10(volume)`; `proxy_pbr_book_multiple = market_cap_b / |roe_pct|`.

**Clear Evidence & Findings (`N = 167` Semiconductor Companies):**
- **proxy_estimate_reaction_shock vs daily_return:** There is a very strong positive (both go up together) link (statistically significant). Exact numbers: `Pearson r = 0.996716`, `Spearman rho = 0.99949`, `Adj R2 = 0.993404`, `OLS line: Y = 0.000387 + (0.14912) * X`, `t = 158.1178`, `p = 0.0` (`***`), `RMSE = 0.00431`.
- **proxy_estimate_reaction_shock vs pe_ratio:** There is a almost zero positive (both go up together) link (not statistically significant). Exact numbers: `Pearson r = 0.076862`, `Spearman rho = 0.078025`, `Adj R2 = -0.000117`, `OLS line: Y = 27.506266 + (2.111818) * X`, `t = 0.9902`, `p = 0.323506` (`ns`), `RMSE = 9.746554`.
- **proxy_estimate_reaction_shock vs roe_pct:** There is a almost zero positive (both go up together) link (not statistically significant). Exact numbers: `Pearson r = 0.071604`, `Spearman rho = 0.078025`, `Adj R2 = -0.000902`, `OLS line: Y = 19.430281 + (1.591949) * X`, `t = 0.9221`, `p = 0.357802` (`ns`), `RMSE = 7.889842`.

**Final Answer for Q7:** Yes, the data (`N = 167`) gives clear evidence for strong relationships in `proxy_estimate_reaction_shock vs daily_return` (`r = 0.996716`, `p = 0.0`). Other pairs with high `p-value` (`ns`) show little or no direct linear effect.

## Research Question & Simple Final Conclusion (A2 Level)

### Question 8: How does company debt and valuation load affect price volatility, profit (ROE), and market size?

**Formulas Used in This Analysis:**
- **OLS Linear Regression:** `Y = b0 + b1 * X + e` (We use this line to see how `Y` changes when `X` grows by 1 unit across `N = 167` companies.)
- **Pearson Correlation (`r`):** `r = sum((X - X_mean)*(Y - Y_mean)) / sqrt(sum((X - X_mean)^2) * sum((Y - Y_mean)^2))` (Measures straight-line link from `-1` to `+1`.)
- **Spearman Rank Correlation (`rho`):** `rho = 1 - (6 * sum(d^2)) / (N * (N^2 - 1))` (Measures rank-order link so extreme values do not distort the result.)
- **Adjusted R-squared (`Adj R2`):** `Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))` (Shows how much of `Y` is explained by `X`.)
- **Statistical Significance (`t` and `p`):** `t = b1 / SE(b1)` (If `p < 0.05`, the link is statistically real, marked with `**` or `***`; if `p >= 0.10`, it is not significant, marked `ns`.)
- **Proxy Formulas:** `proxy_debt_valuation_load = market_cap_b / pe_ratio`; `proxy_estimate_reaction_shock = daily_return * log10(volume)`; `proxy_pbr_book_multiple = market_cap_b / |roe_pct|`.

**Clear Evidence & Findings (`N = 167` Semiconductor Companies):**
- **proxy_debt_valuation_load vs return_volatility:** There is a almost zero negative (one goes up, the other goes down) link (not statistically significant). Exact numbers: `Pearson r = -0.02121`, `Spearman rho = -0.021375`, `Adj R2 = -0.005608`, `OLS line: Y = 0.04486 + (-0.000204) * X`, `t = -0.2725`, `p = 0.785574` (`ns`), `RMSE = 0.044868`.
- **proxy_debt_valuation_load vs roe_pct:** There is a very strong negative (one goes up, the other goes down) link (statistically significant). Exact numbers: `Pearson r = -0.756348`, `Spearman rho = -1.0`, `Adj R2 = 0.569469`, `OLS line: Y = 27.360944 + (-1.280956) * X`, `t = -14.8516`, `p = 0.0` (`***`), `RMSE = 5.174576`.
- **proxy_debt_valuation_load vs market_cap_b:** There is a very strong positive (both go up together) link (statistically significant). Exact numbers: `Pearson r = 0.997604`, `Spearman rho = 1.0`, `Adj R2 = 0.995186`, `OLS line: Y = 49.41437 + (13.650376) * X`, `t = 185.2432`, `p = 0.0` (`***`), `RMSE = 4.420955`.

**Final Answer for Q8:** Yes, the data (`N = 167`) gives clear evidence for strong relationships in `proxy_debt_valuation_load vs roe_pct` (`r = -0.756348`, `p = 0.0`), `proxy_debt_valuation_load vs market_cap_b` (`r = 0.997604`, `p = 0.0`). Other pairs with high `p-value` (`ns`) show little or no direct linear effect.

## Research Question & Simple Final Conclusion (A2 Level)

### Question 9: How do the Price-to-Book (PBR) proxy, debt load, estimate shock, PE ratio, and ROE work together?

**Formulas Used in This Analysis:**
- **OLS Linear Regression:** `Y = b0 + b1 * X + e` (We use this line to see how `Y` changes when `X` grows by 1 unit across `N = 167` companies.)
- **Pearson Correlation (`r`):** `r = sum((X - X_mean)*(Y - Y_mean)) / sqrt(sum((X - X_mean)^2) * sum((Y - Y_mean)^2))` (Measures straight-line link from `-1` to `+1`.)
- **Spearman Rank Correlation (`rho`):** `rho = 1 - (6 * sum(d^2)) / (N * (N^2 - 1))` (Measures rank-order link so extreme values do not distort the result.)
- **Adjusted R-squared (`Adj R2`):** `Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))` (Shows how much of `Y` is explained by `X`.)
- **Statistical Significance (`t` and `p`):** `t = b1 / SE(b1)` (If `p < 0.05`, the link is statistically real, marked with `**` or `***`; if `p >= 0.10`, it is not significant, marked `ns`.)
- **Proxy Formulas:** `proxy_debt_valuation_load = market_cap_b / pe_ratio`; `proxy_estimate_reaction_shock = daily_return * log10(volume)`; `proxy_pbr_book_multiple = market_cap_b / |roe_pct|`.

**Clear Evidence & Findings (`N = 167` Semiconductor Companies):**
- **proxy_pbr_book_multiple vs pe_ratio:** There is a very strong negative (one goes up, the other goes down) link (statistically significant). Exact numbers: `Pearson r = -0.807795`, `Spearman rho = -1.0`, `Adj R2 = 0.650427`, `OLS line: Y = 37.948744 + (-1.157109) * X`, `t = -17.603`, `p = 0.0` (`***`), `RMSE = 5.762282`.
- **proxy_pbr_book_multiple vs roe_pct:** There is a very strong negative (one goes up, the other goes down) link (statistically significant). Exact numbers: `Pearson r = -0.767791`, `Spearman rho = -1.0`, `Adj R2 = 0.587015`, `OLS line: Y = 27.461872 + (-0.889944) * X`, `t = -15.3932`, `p = 0.0` (`***`), `RMSE = 5.068035`.
- **proxy_debt_valuation_load vs proxy_pbr_book_multiple:** There is a very strong positive (both go up together) link (statistically significant). Exact numbers: `Pearson r = 0.999798`, `Spearman rho = 1.0`, `Adj R2 = 0.999593`, `OLS line: Y = -0.019727 + (1.460847) * X`, `t = 638.3827`, `p = 0.0` (`***`), `RMSE = 0.13729`.
- **proxy_estimate_reaction_shock vs proxy_pbr_book_multiple:** There is a almost zero negative (one goes up, the other goes down) link (not statistically significant). Exact numbers: `Pearson r = -0.095428`, `Spearman rho = -0.078025`, `Adj R2 = 0.003101`, `OLS line: Y = 9.024597 + (-1.830398) * X`, `t = -1.2314`, `p = 0.219923` (`ns`), `RMSE = 6.793259`.

**Final Answer for Q9:** Yes, the data (`N = 167`) gives clear evidence for strong relationships in `proxy_pbr_book_multiple vs pe_ratio` (`r = -0.807795`, `p = 0.0`), `proxy_pbr_book_multiple vs roe_pct` (`r = -0.767791`, `p = 0.0`), `proxy_debt_valuation_load vs proxy_pbr_book_multiple` (`r = 0.999798`, `p = 0.0`). Other pairs with high `p-value` (`ns`) show little or no direct linear effect.
