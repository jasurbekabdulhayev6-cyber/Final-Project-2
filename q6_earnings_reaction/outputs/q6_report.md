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

---

# Q6: Earnings Yield, ROE & Return Reaction Sensitivity (N=167)

- **Sample Size:** $N = 167$ Semiconductor companies (out of 4836 catalog firms, 3.4533%)

## Econometric Methodology & Formulas
- 1. OLS Linear Model: Y_i = beta_0 + beta_1 * X_i + epsilon_i  (estimated across N=167 Semiconductor firms)
- 2. Pearson Linear Correlation: r = sum((X_i - X_bar)*(Y_i - Y_bar)) / sqrt(sum((X_i - X_bar)^2) * sum((Y_i - Y_bar)^2))
- 3. Spearman Rank Correlation: rho = 1 - (6 * sum(d_i^2)) / (N * (N^2 - 1))
- 4. Adjusted R-squared: Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))
- 5. Hypothesis Test: t = beta_1 / SE(beta_1), two-tailed p-value (*** p<0.01, ** p<0.05, * p<0.10), RMSE = sqrt(mean(epsilon_i^2))
- 6. Proxy Definitions: proxy_debt_valuation_load = market_cap_b / pe_ratio; proxy_estimate_reaction_shock = daily_return * log10(volume); proxy_pbr_book_multiple = market_cap_b / |roe_pct|

## OLS Regression & Correlation Results ($N=167$)

| Variable Pair | N | Pearson r | Spearman rho | R² | Adj R² | Slope (beta_1) | Intercept (beta_0) | t-stat | p-value | Sig | RMSE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| earnings_yield vs roe_pct | 167 | -0.927524 | -1.0 | 0.860301 | 0.859455 | -5.88795 | 43.316889 | -31.8765 | 0.0 | *** | 2.956521 |
| earnings_yield vs daily_return | 167 | -0.090832 | -0.064974 | 0.00825 | 0.00224 | -0.00388 | 0.015317 | -1.1716 | 0.243051 | ns | 0.05301 |
| roe_pct vs return_volatility | 167 | 0.024944 | 0.021375 | 0.000622 | -0.005435 | 0.000142 | 0.040848 | 0.3205 | 0.74899 | ns | 0.044864 |

## Chart Color Legend
- **Strong Positive (r >= 0.70)** (`#1d4ed8`)
- **Moderate/Weak Positive (0 < r < 0.70)** (`#0d9488`)
- **Weak/Moderate Negative (-0.70 < r < 0)** (`#d97706`)
- **Strong Negative (r <= -0.70)** (`#dc2626`)
- **Adjusted R2 / Spearman Rho** (`#6d28d9`)

## Final Panel Moments & Completion Audit (N=167)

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

### Q1-Q9 Completion Summary
- **Q1**: N=167, pairs=3, svgs=3
- **Q2**: N=167, pairs=3, svgs=3
- **Q3**: N=167, pairs=3, svgs=3
- **Q4**: N=167, pairs=3, svgs=3
- **Q5**: N=167, pairs=3, svgs=3
- **Q6**: N=167, pairs=3, svgs=3
- **Q7**: N=167, pairs=3, svgs=3
- **Q8**: N=167, pairs=3, svgs=3
- **Q9**: N=167, pairs=4, svgs=3
