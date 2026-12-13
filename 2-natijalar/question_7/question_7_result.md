# Question 7: Estimate Errors and Directional Bias

**Question:** How inaccurate are estimates for semiconductor companies, and are errors biased in one direction?

## Calculation Method and Formula
- Directional bias check via `mean` and `median` of reaction shock plus `Pearson r` against `PE`.

## Chart and Results
- Chart file: [`../question_7/q7_estimate_shock_and_bias.svg`](../question_7/q7_estimate_shock_and_bias.svg)

- Mean reaction shock: **-0.005476**; Median: **-0.001031**; `Shock` vs `PE` `r`: **0.0769**.

## One-Sentence Summary
Reaction shock mean (-0.005476) and median (-0.001031) sit very close to zero, with weak correlation against PE ratio (r = 0.0769).

**Confidence Level:** Low-Medium (direct analyst consensus estimates and revision history tables were not available in local files).


## Question Conclusion
Conclusion for Question 7: Average and middle (`Median`) reaction values stay very close to zero, showing no strong one-sided shift in the cross-sectional data.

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
