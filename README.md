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
