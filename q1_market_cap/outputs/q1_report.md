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

---

# Q1: Market Cap Ranking, Listing Momentum & Sector Leadership (N=167)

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
| rank_momentum vs market_cap_b | 167 | -0.94771 | -1.0 | 0.898154 | 0.897537 | -208.556458 | 238.297769 | -38.1458 | 0.0 | *** | 20.395256 |
| rank_momentum vs close | 167 | -0.92957 | -1.0 | 0.8641 | 0.863276 | -391.074982 | 371.532437 | -32.3903 | 0.0 | *** | 45.039911 |
| tier_score vs market_cap_b | 167 | 0.94771 | 1.0 | 0.898154 | 0.897537 | 695.188165 | -456.890401 | 38.1458 | 0.0 | *** | 20.395254 |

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
