# Question 4: Volume Spikes and Subsequent Price Action

**Question:** What happens to semiconductor stock prices after a sharp volume spike, and does it differ from the market?

## Calculation Method and Formula
- Spike rule: volume intensity `>= 1.5` standard deviations above mean (`n={len(spikes)}` firms).
- Comparison: high-volume spike firms vs. full panel baseline.

## Chart and Results
- Chart file: [`../question_4/q4_volume_spike_vs_base.svg`](../question_4/q4_volume_spike_vs_base.svg)

- High-volume spike firms: **27**.
- Spike average return: **-1.0726%**; Baseline average return: **-0.0430%**.

## One-Sentence Summary
High-volume firms (>=1.5 SD) show a different average return (-1.0726%) from the panel baseline (-0.0430%), while volume-to-volatility correlation is low (r = -0.0181).

**Confidence Level:** Medium (panel cross-section used; exact event-day `shift(1)` and `+5/+10/+20` day forward windows require full daily time series).


## Question Conclusion
Conclusion for Question 4: High-volume firms differ from the overall average, although higher volume does not automatically create higher price swings on its own.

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
