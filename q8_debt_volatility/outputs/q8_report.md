# Q8: Debt/Leverage Valuation Load & Volatility Analysis (N=167)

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
| proxy_debt_valuation_load vs return_volatility | 167 | -0.02121 | -0.021375 | 0.00045 | -0.005608 | -0.000204 | 0.04486 | -0.2725 | 0.785574 | ns | 0.044868 |
| proxy_debt_valuation_load vs roe_pct | 167 | -0.756348 | -1.0 | 0.572062 | 0.569469 | -1.280956 | 27.360944 | -14.8516 | 0.0 | *** | 5.174576 |
| proxy_debt_valuation_load vs market_cap_b | 167 | 0.997604 | 1.0 | 0.995215 | 0.995186 | 13.650376 | 49.41437 | 185.2432 | 0.0 | *** | 4.420955 |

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
