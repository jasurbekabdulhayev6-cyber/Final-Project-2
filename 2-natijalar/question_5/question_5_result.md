# Question 5: Operating Profitability and Stock Returns

**Question:** Did companies with higher or rising margins within the sector deliver higher returns?

## Calculation Method and Formula
- Association metrics: `Pearson r` and `Spearman rho` across `ROE`, `PE`, and `Market Cap`.

## Chart and Results
- Chart file: [`../question_5/q5_profitability_and_valuation.svg`](../question_5/q5_profitability_and_valuation.svg)

- `ROE` vs `PE`: Pearson `r = 0.9975`, Spearman `rho = 1.0000`.
- `ROE` vs `Market Cap`: Pearson `r = -0.7865`.

## One-Sentence Summary
Return on equity correlates positively with valuation multiple (Pearson r = 0.9975, Spearman rho = 1.0000) but negatively with market capitalization (r = -0.7865).

**Confidence Level:** Medium (panel `ROE` and `PE` indicators used; dedicated historical operating margin series and `E` flags were not separately present).
