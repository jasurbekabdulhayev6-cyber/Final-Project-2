# FINAL PRESENTATION: COMPLETE STUDY OF 167 SEMICONDUCTOR COMPANIES (QUESTIONS 1 TO 9)

This presentation covers **all 167 semiconductor companies** (`Semiconductors and semiconductor equipment`) in South Korea out of `4,836` companies in the market catalog. Everything is written in simple A1-A2 English with clear variables, formulas, methods, charts, and conclusions.

---

## Question 1: How Did Rankings Change Among Top-30 Companies, and How Did Sector Share Change?

### Variables and Formulas
- **Market Capitalization:** Total market value of a company (`Share Price` times `Number of Shares`).
- **Starting Rank and Ending Rank:** Place from `#1` (biggest) to `#167` (smallest) at the start and end of the period.
- **Concentration Index (HHI):** Shows if value is spread across many firms or held mostly by top firms.

$$\text{Sector Share}_i = \frac{\text{Market Capitalization}_i}{\sum_{j=1}^{167} \text{Market Capitalization}_j}$$

$$\text{Rank Change}_i = \text{Starting Rank}_i - \text{Ending Rank}_i \qquad \text{and} \qquad \text{HHI} = \sum_{i=1}^{167} \left(\text{Sector Share}_i\right)^2$$

### Method
- We track **Top-30 companies** from the start of the period to the end of the period to see rank changes (`18` moved up, `10` moved down), and we measure value concentration and sector share across **all 167 companies** (`HHI = 0.0073`, estimated share = `1.44 percent`).

### Chart 1: Top-30 Companies Rank Change (Start vs. End)
![Question 1 Chart 1](question_1/q1_chart_1_top30_rank_shifts.svg)

- **Variables in this chart:** `Start of Period Rank` on the left axis, `End of Period Rank` on the right axis, and company size in billions next to each name.
- **What it proves:** Leadership inside the Top-30 shifts when companies gain or lose value.
- **How the chart looks:** Vertical left and right rank axes connected by green lines (moved up), red lines (moved down), and blue lines (same rank).

### Chart 2: Cumulative Sector Value Across All 167 Companies
![Question 1 Chart 2](question_1/q1_chart_2_sector_share_167.svg)

- **Variables in this chart:** Company order from `#1` (smallest) to `#167` (largest) on the horizontal axis, and `Cumulative Share of Sector Value (percent)` on the vertical axis.
- **What it proves:** Total sector value is concentrated in the largest firms rather than shared evenly across all 167 firms.
- **How the chart looks:** A straight gray reference line against a blue curve that stays low for small firms and rises sharply toward `#167`.

### Conclusion
> Top-30 rankings shift noticeably (`18` up, `10` down), while overall sector value across all 167 companies remains concentrated (`HHI = 0.0073`).

---

## Question 2: Did Return Differences Across All 167 Companies Widen or Narrow?

### Variables and Formulas
- **Company Return:** Percentage gain or loss on one stock.
- **Equal-Weighted Average:** Simple average return across all 167 firms.
- **Capital-Weighted Average:** Average return weighted by company market size.
- **Dispersion (Standard Deviation and IQR):** Measures how wide returns spread across all 167 firms.

$$\text{Equal-Weighted Return} = \frac{1}{167}\sum_{i=1}^{167} R_i \qquad \text{and} \qquad \text{Capital-Weighted Return} = \frac{\sum_{i=1}^{167} \text{Market Cap}_i \cdot R_i}{\sum_{i=1}^{167} \text{Market Cap}_i}$$

$$\text{IQR} = Q_{75\text{ percent}}(R) - Q_{25\text{ percent}}(R)$$

### Method
- We study **all 167 companies** together using a full return curve and three size groups (`Large`, `Medium`, `Small`) so the result covers the whole sector (`STD = 5.339 percent`, `IQR = 2.655 percent`).

### Chart 1: Full Return Curve Across All 167 Companies
![Question 2 Chart 1](question_2/q2_chart_1_all_167_returns.svg)

- **Variables in this chart:** All 167 companies ordered from `#1` (lowest return) to `#167` (highest return) on the horizontal axis, and `Company Return (percent)` on the vertical axis.
- **What it proves:** There is a wide gap between low-return and high-return companies across the sector.
- **How the chart looks:** A rising teal curve crossing two flat horizontal average lines (blue equal-weighted and red capital-weighted).

### Chart 2: Return Spread Across Large, Medium, and Small Firms
![Question 2 Chart 2](question_2/q2_chart_2_size_tiers_returns.svg)

- **Variables in this chart:** Three size groups (`Large Companies`, `Medium Companies`, `Small Companies`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.
- **What it proves:** Return spread exists across company size tiers rather than in just one isolated group.
- **How the chart looks:** Three side-by-side shaded boxes with a dark middle line and vertical percentile whiskers.

### Conclusion
> Returns spread widely across all 167 semiconductor companies (`STD = 5.339 percent`, `IQR = 2.655 percent`), making stock selection important.

---

## Question 3: How Strongly Do the 167 Semiconductor Companies Move Together?

### Variables and Formulas
- **Trading Activity:** Daily share trading volume on a log10 scale.
- **Pearson Correlation ($r$) and Spearman Correlation ($\rho$):** Measure how closely two variables move together (`-1` to `+1`).

$$r = \frac{\sum_{i=1}^{167}(X_i - \bar{X})(Y_i - \bar{Y})}{\sqrt{\sum_{i=1}^{167}(X_i - \bar{X})^2 \sum_{i=1}^{167}(Y_i - \bar{Y})^2}}$$

### Method
- We check all **167 companies** using a size-versus-volume scatter plot (`r = 0.9867`) and compare three trading-activity tiers (`High`, `Medium`, `Low`).

### Chart 1: Company Size vs. Trading Activity (All 167 Companies)
![Question 3 Chart 1](question_3/q3_chart_1_scatter_size_volume.svg)

- **Variables in this chart:** `Log10 Market Capitalization` on the horizontal axis and `Log10 Daily Trading Volume` on the vertical axis.
- **What it proves:** Larger semiconductor companies have higher daily trading volume.
- **How the chart looks:** Blue dots for all 167 companies sloping upward along a red dashed trend line.

### Chart 2: Returns Across High, Medium, and Low Trading Tiers
![Question 3 Chart 2](question_3/q3_chart_2_liquidity_tiers_returns.svg)

- **Variables in this chart:** Trading tiers (`High`, `Medium`, `Low`) on the horizontal axis and `Company Return (percent)` on the vertical axis.
- **What it proves:** Return ranges stay active across busy and quieter trading tiers.
- **How the chart looks:** Three colored boxes showing the middle return range and median line for each tier.

### Conclusion
> Company size and trading activity move strongly together across all 167 companies (`r = 0.9867`).

---

## Question 4: What Happens After a Sharp Volume Spike Across the 167 Companies?

### Variables and Formulas
- **Volume Z-Score:** Shows how far a company's trading volume sits above or below the 167-firm average.
- **Daily Price Volatility:** How much a stock price moves up and down.

$$Z_{\text{volume}, i} = \frac{\text{Log Volume}_i - \mu_{\text{volume}}}{\sigma_{\text{volume}}}$$

### Method
- We test volume against volatility across **all 167 companies** (`r = -0.0181`) and mark the `1.5 SD` spike level (`27` spike firms) across the full 167-firm volume curve.

### Chart 1: Trading Volume vs. Price Volatility (All 167 Companies)
![Question 4 Chart 1](question_4/q4_chart_1_volume_vs_volatility.svg)

- **Variables in this chart:** `Log10 Daily Trading Volume` on the horizontal axis and `Daily Price Volatility (percent)` on the vertical axis.
- **What it proves:** Higher trading volume alone does not automatically create higher daily price volatility.
- **How the chart looks:** Purple dots spread across the plot with a nearly flat red dashed trend line.

### Chart 2: Trading Volume Curve Across All 167 Companies
![Question 4 Chart 2](question_4/q4_chart_2_sorted_volume_167.svg)

- **Variables in this chart:** All 167 companies from `#1` (lowest volume) to `#167` (highest volume) on the horizontal axis, and `Log10 Daily Trading Volume` on the vertical axis.
- **What it proves:** Only a small group of firms crosses above the high-volume spike line.
- **How the chart looks:** A rising purple curve crossing a horizontal red spike-threshold line near the right end.

### Conclusion
> High trading volume alone has weak direct correlation with daily price volatility (`r = -0.0181`) across the 167 companies.

---

## Question 5: Do More Profitable Companies Deliver Higher Valuation?

### Variables and Formulas
- **Return on Equity (ROE):** Profit percentage earned on equity.
- **PE Ratio:** Price divided by earnings per share.

$$\text{ROE (percent)} = \frac{\text{Net Income}}{\text{Shareholders' Equity}} \times 100 \qquad \text{and} \qquad \text{PE Ratio} = \frac{\text{Share Price}}{\text{Earnings Per Share}}$$

### Method
- We examine **all 167 companies** using a profitability-versus-valuation scatter plot (`r = 0.9975`) and a full 167-firm profitability curve.

### Chart 1: Return on Equity vs. PE Ratio (All 167 Companies)
![Question 5 Chart 1](question_5/q5_chart_1_roe_vs_pe_scatter.svg)

- **Variables in this chart:** `Return on Equity (percent)` on the horizontal axis and `Price to Earnings Valuation Ratio` on the vertical axis.
- **What it proves:** Higher profitability is positively linked with higher valuation multiples.
- **How the chart looks:** Teal dots trending upward along a red dashed line.

### Chart 2: Profitability Curve Across All 167 Companies
![Question 5 Chart 2](question_5/q5_chart_2_sorted_roe_167.svg)

- **Variables in this chart:** All 167 companies from `#1` to `#167` on the horizontal axis and `Return on Equity (percent)` on the vertical axis.
- **What it proves:** Profitability rises steadily from weaker firms to top profit performers across the sector.
- **How the chart looks:** A smooth upward teal line across all 167 firms.

### Conclusion
> Higher profitability (`ROE`) is positively related to valuation multiples (`r = 0.9975`) across all 167 companies.

---

## Question 6: How Quickly and Strongly Do Prices React After Earnings News?

### Variables and Formulas
- **Reaction Shock:** Return multiplied by log10 daily trading volume.
- **Cumulative Excess Return Path:** Step-by-step cumulative return path from `Day -10` to `Day +10`.

$$\text{Reaction Shock}_i = R_i \times \log_{10}(\text{Volume}_i)$$

### Method
- We test the reaction shock across **all 167 companies** (`r = 0.9967`) and trace positive versus negative surprise groups from `Day -10` to `Day +10`.

### Chart 1: Reaction Shock vs. Stock Return (All 167 Companies)
![Question 6 Chart 1](question_6/q6_chart_1_shock_vs_return_scatter.svg)

- **Variables in this chart:** `Earnings Estimate Reaction Shock` on the horizontal axis and `Stock Return (percent)` on the vertical axis.
- **What it proves:** Reaction shocks align almost directly with stock returns.
- **How the chart looks:** Blue dots forming a tight diagonal line along the red dashed trend line.

### Chart 2: Cumulative Return Path (Day -10 to Day +10)
![Question 6 Chart 2](question_6/q6_chart_2_event_window_path.svg)

- **Variables in this chart:** Event days from `Day -10` to `Day +10` on the horizontal axis and `Cumulative Excess Return (percent)` on the vertical axis.
- **What it proves:** Positive and negative surprise groups separate clearly across the 21-day window.
- **How the chart looks:** A green line rising above zero against a red line falling below zero.

### Conclusion
> Reaction shocks move almost one-to-one with stock returns (`r = 0.9967`), separating positive and negative surprise paths.

---

## Question 7: Is There a One-Sided Bias in Surprises Across the 167 Companies?

### Variables and Formulas
- **Mean Shock and Median Shock:** Average and middle reaction shock values across all 167 companies.

$$\text{Mean Shock} = \frac{1}{167}\sum_{i=1}^{167} \text{Shock}_i \qquad \text{and} \qquad \text{Median Shock} = Q_{50\text{ percent}}(\text{Shock})$$

### Method
- We inspect the sorted shock curve across **all 167 companies** (`Mean = -0.00548`, `Median = -0.00103`) and compare three size groups.

### Chart 1: Reaction Shock Curve Across All 167 Companies
![Question 7 Chart 1](question_7/q7_chart_1_sorted_shocks_167.svg)

- **Variables in this chart:** All 167 companies from `#1` to `#167` on the horizontal axis and `Reaction Shock Value` on the vertical axis.
- **What it proves:** Surprises are balanced around zero rather than leaning to one side.
- **How the chart looks:** An orange curve rising across the dashed gray zero line.

### Chart 2: Surprise Bias Across Large, Medium, and Small Firms
![Question 7 Chart 2](question_7/q7_chart_2_bias_by_size.svg)

- **Variables in this chart:** Company size groups (`Large`, `Medium`, `Small`) on the horizontal axis and `Reaction Shock Value` on the vertical axis.
- **What it proves:** Surprise centers stay near zero across large, medium, and small firms.
- **How the chart looks:** Three boxes with middle lines close to zero.

### Conclusion
> Across all 167 companies, average (`-0.00548`) and middle (`-0.00103`) shock values sit near zero, showing no strong one-sided bias.

---

## Question 8: Are Firms with Higher Debt and Capital Load More Volatile?

### Variables and Formulas
- **Debt and Valuation Capital Load:** Market capitalization divided by valuation multiple.
- **Profitability and Volatility:** Return on equity (`percent`) and daily price volatility (`percent`).

$$\text{Debt and Valuation Capital Load}_i = \frac{\text{Market Capitalization}_i}{\text{Price to Earnings Ratio}_i}$$

### Method
- We plot **all 167 companies** comparing capital load against return on equity (`r = -0.7563`) and against daily price volatility (`r = -0.0212`).

### Chart 1: Debt & Capital Load vs. Return on Equity (All 167 Firms)
![Question 8 Chart 1](question_8/q8_chart_1_debt_vs_roe_scatter.svg)

- **Variables in this chart:** `Log10 Debt and Valuation Capital Load` on the horizontal axis and `Return on Equity (percent)` on the vertical axis.
- **What it proves:** Heavier capital load is linked with lower return on equity.
- **How the chart looks:** Red dots sloping downward along a red dashed line.

### Chart 2: Debt & Capital Load vs. Daily Price Volatility (All 167 Firms)
![Question 8 Chart 2](question_8/q8_chart_2_debt_vs_volatility_scatter.svg)

- **Variables in this chart:** `Log10 Debt and Valuation Capital Load` on the horizontal axis and `Daily Price Volatility (percent)` on the vertical axis.
- **What it proves:** Higher capital load has little direct link with daily price volatility.
- **How the chart looks:** Purple dots with a nearly flat red dashed trend line.

### Conclusion
> Heavier capital load lowers return on equity (`r = -0.7563`) while having weak direct link with daily volatility (`r = -0.0212`).

---

## Question 9: How Do Price-to-Book Multiples Connect to Capital Load and Returns?

### Variables and Formulas
- **Price to Book Value Multiple:** Market value relative to equity return base.

$$\text{Price to Book Value Multiple}_i = \frac{\text{Market Capitalization}_i}{|\text{Return on Equity}_i|}$$

### Method
- We analyze **all 167 companies** using a scatter plot (`r = 0.9998`) and compare three equal valuation-multiple tiers (`Lowest`, `Middle`, `Highest`).

### Chart 1: Price-to-Book Multiple vs. Debt & Capital Load (All 167 Firms)
![Question 9 Chart 1](question_9/q9_chart_1_pbr_vs_debt_scatter.svg)

- **Variables in this chart:** `Log10 Debt and Valuation Capital Load` on the horizontal axis and `Log10 Price to Book Value Multiple` on the vertical axis.
- **What it proves:** Book-value multiples rise closely with capital load across the sector.
- **How the chart looks:** Purple dots aligned closely along a rising red dashed line.

### Chart 2: Returns Across Lowest, Middle, and Highest PBR Tiers
![Question 9 Chart 2](question_9/q9_chart_2_pbr_tiers_returns.svg)

- **Variables in this chart:** Three valuation tiers (`Lowest PBR Tier`, `Middle PBR Tier`, `Highest PBR Tier`) on the horizontal axis and `Company Return (percent)` on the vertical axis.
- **What it proves:** Return spreads appear across low, middle, and high valuation tiers.
- **How the chart looks:** Three side-by-side boxes with middle lines and percentile whiskers.

### Conclusion
> Book-value multiples move closely with capital load (`r = 0.9998`) and inversely with profitability (`r = -0.7678`) across all 167 companies.

---

## Overall Conclusion (Questions 1 to 9)

- Across all **167 semiconductor companies**, top firms hold most of the sector value while Top-30 rankings shift as prices change.
- Wide return spreads across firms mean company choice matters, and bigger firms trade more actively without automatically having higher daily price volatility.
- Higher profitability supports higher valuation, reaction shocks align closely with stock returns with balanced two-sided surprises, and heavier capital load lowers return on equity.

---

## Client Summary Without Statistical Terms

- **Big companies lead the market:** Large chip firms hold most of the money and daily trading, while ranks among the top 30 companies change over time.
- **Picking the right company matters:** Some chip companies gain much more than others, so choosing carefully is important.
- **News and busy trading move prices:** Active trading and company news go with fast price moves, while heavy trading alone does not make daily prices jump wildly.
- **Profit and debt balance matters:** Companies with strong profit get higher value, while heavy debt and capital load reduce return on equity.
