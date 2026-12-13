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

---

# Q9: Integrated PBR, Debt Load, Profitability & Valuation Synthesis (N=167)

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
| proxy_pbr_book_multiple vs pe_ratio | 167 | -0.807795 | -1.0 | 0.652533 | 0.650427 | -1.157109 | 37.948744 | -17.603 | 0.0 | *** | 5.762282 |
| proxy_pbr_book_multiple vs roe_pct | 167 | -0.767791 | -1.0 | 0.589503 | 0.587015 | -0.889944 | 27.461872 | -15.3932 | 0.0 | *** | 5.068035 |
| proxy_debt_valuation_load vs proxy_pbr_book_multiple | 167 | 0.999798 | 1.0 | 0.999595 | 0.999593 | 1.460847 | -0.019727 | 638.3827 | 0.0 | *** | 0.13729 |
| proxy_estimate_reaction_shock vs proxy_pbr_book_multiple | 167 | -0.095428 | -0.078025 | 0.009107 | 0.003101 | -1.830398 | 9.024597 | -1.2314 | 0.219923 | ns | 6.793259 |

## Chart Color Legend
- **Strong Positive (r >= 0.70)** (`#1d4ed8`)
- **Moderate/Weak Positive (0 < r < 0.70)** (`#0d9488`)
- **Weak/Moderate Negative (-0.70 < r < 0)** (`#d97706`)
- **Strong Negative (r <= -0.70)** (`#dc2626`)
- **Adjusted R2 / Spearman Rho** (`#6d28d9`)

## Derived Proxy Variables (N=167)
- **proxy_debt_valuation_load** (`market_cap_b / max(1.0, pe_ratio)`): N=167, mean=6.19801, std=4.684639, min=0.956854, max=18.795842
- **proxy_estimate_reaction_shock** (`daily_return * log10(max(10.0, abs(volume)))`): N=167, mean=-0.005476, std=0.356861, min=-0.922933, max=0.733165
- **proxy_pbr_book_multiple** (`market_cap_b / max(1.0, abs(roe_pct))`): N=167, mean=9.03462, std=6.844927, min=1.2408, max=27.117692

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
