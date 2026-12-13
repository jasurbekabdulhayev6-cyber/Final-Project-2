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
