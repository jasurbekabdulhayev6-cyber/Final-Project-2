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


## Question Conclusion
Conclusion for Question 5: Higher profitability tends to align with higher valuation multiples, while very large firms show more moderate percentage ratios.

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
