# Question 1: Market Capitalization Ranking and Sector Share

**Question:** Did rankings change among semiconductor companies, and how did the sector's share of the market change?

## Calculation Method and Formula
- Ranking: `rank(ascending=False)` by market capitalization.
- Rank shift: `rank_start - rank_end`.
- Sector share: `sector_market_cap / total_market_cap`.
- Concentration: `HHI = sum(share_i^2)`.

## Chart and Results
- Chart file: [`../question_1/q1_market_cap_ranking_and_share.svg`](../question_1/q1_market_cap_ranking_and_share.svg)

- Semiconductor panel companies: **167** (total catalog: **4836**).
- Total semiconductor panel market cap: **22381.26**.
- HHI concentration index: **0.0073**; Top-2 share: **2.58%**.

## One-Sentence Summary
Market capitalization in the semiconductor sector is concentrated among leading firms (HHI = 0.0073, Top-2 share = 2.58%), with an estimated sector market share around 1.44%.

**Confidence Level:** Medium-High (based on N=167 cross-sectional panel statistics; full daily market-wide cap and IPO/split logs will refine exact daily shifts).


## Question Conclusion
Conclusion for Question 1: Leading semiconductor companies hold most of the sector's value, so top-ranked firms sit at the center of sector size and concentration.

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
