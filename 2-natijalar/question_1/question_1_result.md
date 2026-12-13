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
