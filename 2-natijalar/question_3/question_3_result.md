# Question 3: Co-Movement and Sub-Group Relationships

**Question:** How strongly do semiconductor companies move together with each other and with the broader market?

## Calculation Method and Formula
- Correlations: `Pearson r` and `Spearman rho`.
- Sub-groups: memory/leader group (`n={len(mem_firms)}`) vs. equipment/materials group (`n={len(eqp_firms)}`).

## Chart and Results
- Chart file: [`../question_3/q3_comovement_correlations.svg`](../question_3/q3_comovement_correlations.svg)

- Memory/leader group (`55` firms) mean return: **0.6709%**.
- Equipment/materials group (`56` firms) mean return: **-0.0583%**.

## One-Sentence Summary
Market size and trading volume intensity show a strong positive link (Pearson r = 0.9867, Spearman rho = 1.0000), whereas daily returns show weak correlation with market size (r = -0.0885).

**Confidence Level:** Medium (cross-sectional panel evaluation; daily `date x code` heatmaps and 60-day rolling windows require full multi-day return matrices).


## Question Conclusion
Conclusion for Question 3: Company size and trading activity move strongly together, while daily returns also reflect individual company differences.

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
