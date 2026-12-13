# Question 8: Debt Load and Price Volatility

**Question:** Were companies with higher debt ratios more volatile within the sector?

## Calculation Method and Formula
- Association of `proxy_debt_valuation_load` with `return_volatility` and `roe_pct` via `Pearson r` and `Spearman rho`.

## Chart and Results
- Chart file: [`../question_8/q8_debt_load_and_volatility.svg`](../question_8/q8_debt_load_and_volatility.svg)

- `Debt` vs `Volatility`: Pearson `r = -0.0212`, Spearman `rho = -0.0214`.
- `Debt` vs `ROE`: Pearson `r = -0.7563`.

## One-Sentence Summary
Debt/capital load shows low direct correlation with return volatility (r = -0.0212) but a strong negative correlation with return on equity (r = -0.7563).

**Confidence Level:** Medium (uses `proxy_debt_valuation_load` as a derived proxy in place of a direct balance-sheet debt ratio column).
