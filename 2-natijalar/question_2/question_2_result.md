# Question 2: Return Dispersion and Stock Selection Importance

**Question:** How important is picking the right stock within the sector? Did dispersion across companies widen?

## Calculation Method and Formula
- Dispersion: `std` and `IQR = Q75 - Q25` across firms.
- Weighting comparison: `cap-weighted`, `equal-weighted`, and `ex-Top-2` average returns.

## Chart and Results
- Chart file: [`../question_2/q2_return_dispersion_and_weights.svg`](../question_2/q2_return_dispersion_and_weights.svg)

- Cap-weighted return: **-0.2675%**, Equal-weighted: **-0.0430%**, Ex-Top-2: **0.0456%**.
- Top-3 firms: ** (+11.53%),  (+11.79%),  (+12.05%)**.
- Bottom-3 firms: ** (-12.20%),  (-11.94%),  (-11.67%)**.

## One-Sentence Summary
Return dispersion across semiconductor firms is material (STD = 0.0534, IQR = 0.0265), showing that stock selection and leading vs. lagging firms create meaningful return gaps.

**Confidence Level:** Medium (evaluated on cross-sectional panel metrics rather than a multi-month `resample('ME')` time series).


## Question Conclusion
Conclusion for Question 2: Return differences across semiconductor companies are noticeable, which makes choosing the right company important inside the sector.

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
