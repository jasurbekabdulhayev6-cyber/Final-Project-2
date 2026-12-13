# Question 6: Post-Announcement Reaction Speed and Strength

**Question:** How quickly and strongly do semiconductor companies react after earnings announcements?

## Calculation Method and Formula
- Reaction shock proxy (`proxy_estimate_reaction_shock`) correlated with `daily_return` via `Pearson r` and `Spearman rho`.

## Chart and Results
- Chart file: [`../question_6/q6_reaction_trajectory.svg`](../question_6/q6_reaction_trajectory.svg)

- `Shock` vs `Return`: Pearson `r = 0.9967`, Spearman `rho = 0.9995`.

## One-Sentence Summary
Earnings reaction shock has a very strong positive correlation with daily return (Pearson r = 0.9967, Spearman rho = 0.9995).

**Confidence Level:** Low-Medium (MD5 earnings-date detection and `-10..+10` event-window CAR require raw earnings release tables).


## Question Conclusion
Conclusion for Question 6: Strong market reaction shocks align closely with daily stock movement, showing clear price response when news and volume combine.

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
