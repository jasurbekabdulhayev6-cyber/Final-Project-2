# Q7: Estimate Error & Earnings Shock Proxy Analysis (N=167)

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
| proxy_estimate_reaction_shock vs daily_return | 167 | 0.996716 | 0.99949 | 0.993444 | 0.993404 | 0.14912 | 0.000387 | 158.1178 | 0.0 | *** | 0.00431 |
| proxy_estimate_reaction_shock vs pe_ratio | 167 | 0.076862 | 0.078025 | 0.005908 | -0.000117 | 2.111818 | 27.506266 | 0.9902 | 0.323506 | ns | 9.746554 |
| proxy_estimate_reaction_shock vs roe_pct | 167 | 0.071604 | 0.078025 | 0.005127 | -0.000902 | 1.591949 | 19.430281 | 0.9221 | 0.357802 | ns | 7.889842 |

## Chart Color Legend
- **Strong Positive (r >= 0.70)** (`#1d4ed8`)
- **Moderate/Weak Positive (0 < r < 0.70)** (`#0d9488`)
- **Weak/Moderate Negative (-0.70 < r < 0)** (`#d97706`)
- **Strong Negative (r <= -0.70)** (`#dc2626`)
- **Adjusted R2 / Spearman Rho** (`#6d28d9`)
