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


## Question Conclusion
Conclusion for Question 8: Heavier capital and debt load aligns with lower return on equity, showing a trade-off between financial load and profit return.

## Chart Colors and Lines Meaning (Plain Language, No Abbreviations)

- **Blue:** Shows a value above zero (`0.000`), meaning a positive value or upward direction.
- **Red:** Shows a value below zero (`0.000`), meaning a negative value or downward direction.
- **Thick Black Horizontal Line:** Marks the zero (`0.000`) baseline between positive and negative values.
- **Light Gray Horizontal Lines:** Help compare each bar height against the numbers on the left axis.
- **Light Gray Chart Area:** The inner plotting area where all bars and lines are drawn.
- **White Outer Background:** Keeps the chart clean and easy to read.

## How Calculations Were Performed

1. **Data Cleaning and Preparation:** Company codes, names, market segments, market capitalization, share price, trading volume, profitability percentage, valuation ratio, daily return, price volatility, and derived indicators across **167 semiconductor companies** were checked and cleaned so missing or invalid numbers did not break calculations.
2. **Relationship and Rank Checks:** Pairwise relationships were measured using straight-line correlation and rank-order correlation (`1st` to `167th` rank) so extreme company values do not distort the overall pattern.
3. **Group and Share Comparisons:** Companies were ranked by market size, concentration and leading-firm shares were calculated, and weighted vs. unweighted group averages were compared.
4. **Conclusion and Confidence Rating:** Clear findings, one-sentence summaries, and confidence levels based on data availability were recorded for every question.
