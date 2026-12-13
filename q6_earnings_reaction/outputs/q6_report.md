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
