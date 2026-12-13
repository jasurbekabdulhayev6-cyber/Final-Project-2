# Question 9: Low Price-to-Book Firms and Integrated Summary

**Question:** Who were the companies with Price-to-Book below 1 in the sector, and what happened afterward?

## Calculation Method and Formula
- `Pearson r` of `proxy_pbr_book_multiple` with `proxy_debt_valuation_load`, `pe_ratio`, and `roe_pct`, plus count of `PBR < 1` firms.

## Chart and Results
- Chart file: [`../question_9/q9_pbr_and_integration.svg`](../question_9/q9_pbr_and_integration.svg)

- `PBR` vs `Debt`: `r = 0.9998`; `PBR` vs `PE`: `r = -0.8078`; `PBR` vs `ROE`: `r = -0.7678`.
- `PBR < 1` count: **0** / **167**.

## One-Sentence Summary
The Price-to-Book proxy correlates strongly and positively with debt/capital load (r = 0.9998) and negatively with PE (r = -0.8078) and ROE (r = -0.7678), with 0 firms below 1.

**Confidence Level:** Medium (uses derived `proxy_pbr_book_multiple`; raw book value and delisting event logs require separate accounting/delisting files).


## Question Conclusion
Conclusion for Question 9: The book-value multiple moves with capital load and opposite to profitability, helping separate firm profiles across the sector.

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
