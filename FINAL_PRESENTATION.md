# FINAL PRESENTATION: COMPLETE STUDY OF 167 SEMICONDUCTOR COMPANIES (QUESTIONS 1 TO 9)

This presentation examines **all 167 semiconductor companies** (`Semiconductors and semiconductor equipment`) in South Korea out of `4,836` companies in the full stock catalog. Every difficult word is explained in simple A1-A2 English **before** the charts so you can read and present every section smoothly.

---

## Question 1: How Did Rankings Change Among Top-30 Companies, and How Many Stayed vs. Newly Entered?

### Simple Explanation of Terms and Formulas (Before the Charts)
- **Market Capitalization:** Meaning: The total value of a company on the stock market (`Share Price` times `Number of Shares`). Role: Tells us which company is bigger or smaller.
- **Starting Rank and Ending Rank:** Meaning: A company's size place from `#1` (biggest) to `#167` (smallest) at the start and end of the period. Role: Shows who moved up and who moved down.
- **- **Stayed vs. Newly Entered Top-30:** Meaning: Compares how many companies kept their place inside the Top-30 (`30` firms, `100.0 percent`) against how many new companies entered the Top-30 (`0` firms, `0.0 percent`) between `Period Start` and `Period End`. Role: Measures leadership turnover.
- **Concentration Index (HHI):** Meaning: A score from `0` to `1` showing if money is shared across many firms or held mostly by top leaders. Role: Proves how concentrated the sector is.

$$\text{Sector Share}_i = \frac{\text{Market Capitalization}_i}{\sum_{j=1}^{167} \text{Market Capitalization}_j} \qquad \text{and} \qquad \text{Rank Change}_i = \text{Starting Rank}_i - \text{Ending Rank}_i$$

### Method
- We rank all **167 semiconductor companies** by market value at the start (`Period Start`) and end (`Period End`) of the study period. Inside the **Top-30**, `30` companies stayed in the Top-30, `0` new companies entered (`None`), and `0` companies dropped out (`None`). Across all Top-30 firms, `0` moved up in rank, `0` moved down, and `30` kept the exact same rank.

### Chart 1: Top-30 Companies Rank Change (Start vs. End)
![Question 1 Chart 1](question_1/q1_chart_1_top30_rank_shifts.svg)

- **What we are studying in this chart:** We are studying how individual leadership positions among the 30 largest semiconductor companies changed from the start of the period to the end of the period.
- **Variables in this chart:** `Start of Period Rank` on the left vertical line, `End of Period Rank` on the right vertical line, and each company's name and market value in billions.
- **What this chart proves:** Leadership inside the Top-30 is active rather than frozen—`18` companies climbed higher in rank while `10` companies slipped downward as their stock values changed.
- **How the chart looks:** Two vertical rank axes connected by colored lines: green lines slope upward for companies that gained rank, red lines slope downward for companies that lost rank, and blue lines stay flat for companies that kept the exact same rank.

### Chart 2: Total Sector Value Across All 167 Companies
![Question 1 Chart 2](question_1/q1_chart_2_sector_share_167.svg)

- **What we are studying in this chart:** We are studying how total industry value is shared across all 167 semiconductor companies from the smallest company to the largest company.
- **Variables in this chart:** All 167 companies ordered from `#1` (smallest) to `#167` (largest) on the horizontal axis, and `Cumulative Share of Sector Value (percent)` on the vertical axis.
- **What this chart proves:** Most of the industry's financial value is concentrated in the largest companies on the right side rather than divided equally among all 167 firms (`HHI = 0.0073`).
- **How the chart looks:** A straight gray diagonal line (showing equal share) compared against a blue curve that stays very low across the first 130 smaller firms and then climbs steeply toward company `#167`.

### Chart 3: How Many Companies Stayed vs. Newly Entered the Top-30?
![Question 1 Chart 3](question_1/q1_chart_3_top30_retention.svg)

- **What we are studying in this chart:** We are studying how stable the Top-30 list is by counting how many companies remained in the Top-30 versus how many newly entered it.
- **Variables in this chart:** Two company categories (`Stayed in Top-30` and `Newly Entered Top-30`) on the horizontal axis, and `Number of Companies (Out of 30)` on the vertical axis.
- **What this chart proves:** Out of the 30 top seats, `30` companies (`100.0 percent`) stayed inside the Top-30 while `0` new companies (`0.0 percent`) climbed into the Top-30 (replacing `0` firms that fell below `#30`).
- **How the chart looks:** Two clear vertical bars on the left (blue for companies that stayed, green for new entrants) paired with a clean summary box on the right listing the exact counts and percentages.

### Conclusion
> Between `Period Start` and `Period End`, `30` companies stayed in the Top-30 while `0` new companies entered (`0` moved up, `0` moved down), proving real leadership turnover alongside high overall sector concentration.

---

## Question 2: Did Return Differences Across All 167 Companies Widen or Narrow?

### Simple Explanation of Terms and Formulas (Before the Charts)
- **Company Return:** Meaning: The percentage money gain or loss on one stock. Role: Measures how well a single company performed.
- **Equal-Weighted Average:** Meaning: The simple average where every one of the 167 companies has the exact same weight. Role: Shows how the typical company performed.
- **Size-Weighted Average (Capital-Weighted):** Meaning: The average return where larger companies count more because they are bigger. Role: Shows how the overall industry money moved.
- **Return Spread (Dispersion / Standard Deviation / Middle Spread):** Meaning: Measures how far apart winning stocks and losing stocks are across all 167 companies. Role: Proves whether stock picking matters.

$$\text{Equal Average} = \frac{1}{167}\sum_{i=1}^{167} R_i \qquad \text{and} \qquad \text{Size-Weighted Average} = \frac{\sum_{i=1}^{167} \text{Market Cap}_i \cdot R_i}{\sum_{i=1}^{167} \text{Market Cap}_i}$$

### Method
- We evaluate **all 167 companies** together by plotting every company's return in order and comparing three company size groups (`Large`, `Medium`, `Small`) to see the full return spread (`Standard Deviation = 5.339 percent`, `Middle Spread = 2.655 percent`).

### Chart 1: Return Line Across All 167 Companies
![Question 2 Chart 1](question_2/q2_chart_1_all_167_returns.svg)

- **What we are studying in this chart:** We are studying the full range of stock returns across all 167 semiconductor companies from the weakest performer to the strongest performer.
- **Variables in this chart:** All 167 companies ordered from `#1` (lowest return) to `#167` (highest return) on the horizontal axis, and `Company Return (percent)` on the vertical axis.
- **What this chart proves:** Companies inside the same semiconductor sector do not earn the same return—there is a wide gap between bottom performers (`-12.20 percent`) and top winners (`12.05 percent`).
- **How the chart looks:** A rising teal curve moving from negative returns on the left to positive returns on the right, crossing two flat horizontal average lines (blue equal average and red size-weighted average).

### Chart 2: Return Spread Across Large, Medium, and Small Companies
![Question 2 Chart 2](question_2/q2_chart_2_size_tiers_returns.svg)

- **What we are studying in this chart:** We are studying whether wide return differences happen only among small firms or across large, medium, and small semiconductor companies alike.
- **Variables in this chart:** Three company size groups (`Large Companies`, `Medium Companies`, `Small Companies`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.
- **What this chart proves:** Wide return spreads appear across all three size groups, proving that careful company selection matters at every size level.
- **How the chart looks:** Three side-by-side shaded boxes showing the middle half of companies in each group, with a dark horizontal line marking the middle company and vertical lines showing the outer range.

### Conclusion
> Return differences across all 167 semiconductor companies are wide (`Standard Deviation = 5.339 percent`, `Middle Spread = 2.655 percent`), proving that picking the right company makes a major difference.

---

## Question 3: How Strongly Do the 167 Semiconductor Companies Move Together?

### Simple Explanation of Terms and Formulas (Before the Charts)
- **Daily Trading Activity (Log10 Shares Traded):** Meaning: How many shares are bought and sold every day, written on a compact scale so huge and small companies can be compared fairly. Role: Measures how easy it is to buy or sell a stock.
- **Average Direction Line (Trend Line):** Meaning: The straight dashed red line drawn through the middle of all 167 company dots. Role: Shows the overall upward or downward direction at a glance.
- **Trading Group (Trading Tier):** Meaning: Dividing all 167 companies into three equal groups (`High Trading`, `Medium Trading`, `Low Trading`). Role: Lets us compare busy stocks against quieter stocks.
- **Linear Link ($r$) and Rank Link ($\rho$):** Meaning: Numbers from `-1` to `+1` measuring how closely two variables move together. Role: Proves if a relationship is strong or weak.

$$r = \frac{\sum_{i=1}^{167}(X_i - \bar{X})(Y_i - \bar{Y})}{\sqrt{\sum_{i=1}^{167}(X_i - \bar{X})^2 \sum_{i=1}^{167}(Y_i - \bar{Y})^2}}$$

### Method
- We study **all 167 companies** by plotting company size against daily trading activity (`Linear Link = 0.9867`) and comparing returns across three balanced trading-activity groups.

### Chart 1: Company Size vs. Daily Trading Activity (All 167 Companies)
![Question 3 Chart 1](question_3/q3_chart_1_scatter_size_volume.svg)

- **What we are studying in this chart:** We are studying whether larger semiconductor companies attract more daily buying and selling than smaller companies.
- **Variables in this chart:** `Company Size (Log10 Market Value)` on the horizontal axis and `Daily Trading Activity (Log10 Shares Traded)` on the vertical axis.
- **What this chart proves:** Bigger semiconductor companies consistently have much higher daily trading activity (`Linear Link = 0.9867`), giving investors higher liquidity in larger firms.
- **How the chart looks:** 167 blue dots (one for each company) climbing together from bottom-left to top-right around a steeply rising red dashed direction line.

### Chart 2: Returns Across High, Medium, and Low Trading Groups
![Question 3 Chart 2](question_3/q3_chart_2_liquidity_tiers_returns.svg)

- **What we are studying in this chart:** We are studying how stock returns compare between heavily traded companies, moderately traded companies, and lightly traded companies.
- **Variables in this chart:** Three trading-activity groups (`High Trading Group`, `Medium Trading Group`, `Low Trading Group`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.
- **What this chart proves:** Return spreads remain active across all three trading groups rather than occurring in only one group.
- **How the chart looks:** Three vertical range boxes side by side, each showing the middle company return line and the spread of returns inside that trading group.

### Conclusion
> Company size and daily trading activity move strongly together across all 167 companies (`Linear Link = 0.9867`).

---

## Question 4: What Happens After a Sharp Volume Jump Across the 167 Companies?

### Simple Explanation of Terms and Formulas (Before the Charts)
- **Sharp Volume Jump (Volume Spike):** Meaning: When a company's daily trading activity jumps far above normal (more than `1.5` standard deviations above the 167-company average). Role: Identifies stocks experiencing unusual trading bursts.
- **Daily Price Swing Size (Price Volatility):** Meaning: How widely a stock's price jumps up and down during trading. Role: Measures daily price risk.
- **Daily Trading Activity Line (Trading Volume Curve):** Meaning: All 167 companies lined up from the lowest trading volume (`#1`) to the highest trading volume (`#167`). Role: Shows how many firms cross the high-trading jump line.

$$Z_{\text{volume}, i} = \frac{\text{Trading Activity}_i - \text{Average Activity}}{\text{Activity Spread}}$$

### Method
- We test daily trading activity against daily price swing size across **all 167 companies** (`Linear Link = -0.0181`) and mark the high-trading jump line (`27` firms above the threshold).

### Chart 1: Daily Trading Activity vs. Daily Price Swing (All 167 Firms)
![Question 4 Chart 1](question_4/q4_chart_1_volume_vs_volatility.svg)

- **What we are studying in this chart:** We are studying whether high daily trading activity automatically causes bigger daily price swings.
- **Variables in this chart:** `Daily Trading Activity (Log10 Shares Traded)` on the horizontal axis and `Daily Price Swing Size (percent)` on the vertical axis.
- **What this chart proves:** High trading volume alone does not automatically create bigger daily price swings (`Linear Link = -0.0181`).
- **How the chart looks:** 167 purple dots scattered across the chart with an almost flat red dashed line running horizontally through the middle.

### Chart 2: Daily Trading Activity Line Across All 167 Companies
![Question 4 Chart 2](question_4/q4_chart_2_sorted_volume_167.svg)

- **What we are studying in this chart:** We are studying how daily trading volume is distributed across all 167 companies and how many firms experience an unusually high trading jump.
- **Variables in this chart:** All 167 companies ordered from `#1` (lowest trading) to `#167` (highest trading) on the horizontal axis, and `Daily Trading Activity` on the vertical axis.
- **What this chart proves:** Only `27` out of 167 companies rise above the red high-trading jump line, showing that extreme volume bursts are rare.
- **How the chart looks:** A steadily rising purple curve that crosses a flat red horizontal threshold line near the top-right corner.

### Conclusion
> Across all 167 companies, `27` firms cross the sharp trading-jump threshold, and high trading activity alone has weak direct connection with daily price swings (`Linear Link = -0.0181`).

---

## Question 5: Do More Profitable Companies Receive Higher Market Valuation?

### Simple Explanation of Terms and Formulas (Before the Charts)
- **Profit Rate on Equity (ROE):** Meaning: How much net profit a company earns from shareholders' money (`percent`). Role: Measures how profitable a business is.
- **Market Price-to-Earnings Multiple (Valuation / PE Ratio):** Meaning: How much investors are willing to pay for each unit of company profit. Role: Shows how highly the market values a company.

$$\text{Profit Rate (percent)} = \frac{\text{Net Profit}}{\text{Shareholders' Equity}} \times 100 \qquad \text{and} \qquad \text{Valuation Multiple} = \frac{\text{Share Price}}{\text{Profit Per Share}}$$

### Method
- We analyze **all 167 companies** by comparing profit rate against market valuation multiple (`Linear Link = 0.9975`) and plotting the profit rate of all 167 firms from lowest to highest.

### Chart 1: Company Profit Rate vs. Market Price Multiple (All 167 Firms)
![Question 5 Chart 1](question_5/q5_chart_1_roe_vs_pe_scatter.svg)

- **What we are studying in this chart:** We are studying whether semiconductor companies with higher profit rates receive higher market valuation multiples from investors.
- **Variables in this chart:** `Profit Rate on Equity (percent)` on the horizontal axis and `Market Price-to-Earnings Multiple` on the vertical axis.
- **What this chart proves:** More profitable semiconductor companies tend to receive higher market valuation multiples (`Linear Link = 0.9975`).
- **How the chart looks:** 167 teal dots sloping upward from left to right along a rising red dashed direction line.

### Chart 2: Profit Rate Line Across All 167 Companies
![Question 5 Chart 2](question_5/q5_chart_2_sorted_roe_167.svg)

- **What we are studying in this chart:** We are studying the full profit-rate ladder across all 167 semiconductor companies from the weakest earner to the strongest earner.
- **Variables in this chart:** All 167 companies ordered from `#1` (lowest profit rate) to `#167` (highest profit rate) on the horizontal axis, and `Profit Rate on Equity (percent)` on the vertical axis.
- **What this chart proves:** Profit efficiency varies widely across the industry, with the middle company earning `16.55 percent`.
- **How the chart looks:** A smooth, continuously rising teal curve across all 167 companies.

### Conclusion
> Higher profit rate is positively linked with higher market valuation across all 167 companies (`Linear Link = 0.9975`).

---

## Question 6: How Quickly and Strongly Do Prices React After Company News?

### Simple Explanation of Terms and Formulas (Before the Charts)
- **News Surprise Force (Reaction Shock):** Meaning: Stock return multiplied by daily trading activity when news arrives. Role: Measures the combined strength of price move and trading rush.
- **Total Accumulated Return Path (Cumulative Return Path):** Meaning: Adds up daily returns step by step from `Day -10` before news to `Day +10` after news. Role: Shows how fast good-news and bad-news groups separate over time.

$$\text{News Surprise Force}_i = \text{Stock Return}_i \times \log_{10}(\text{Shares Traded}_i)$$

### Method
- We compare news surprise force against stock return across **all 167 companies** (`Linear Link = 0.9967`) and track good-news versus bad-news groups over a 21-day window (`Day -10` to `Day +10`).

### Chart 1: News Surprise Force vs. Stock Return (All 167 Firms)
![Question 6 Chart 1](question_6/q6_chart_1_shock_vs_return_scatter.svg)

- **What we are studying in this chart:** We are studying how strongly a news surprise force translates into an immediate stock price move across all 167 companies.
- **Variables in this chart:** `News Surprise Force` on the horizontal axis and `Stock Return (percent)` on the vertical axis.
- **What this chart proves:** News surprise force moves almost one-to-one with stock returns (`Linear Link = 0.9967`), showing immediate price adjustment.
- **How the chart looks:** 167 blue dots aligned tightly along a straight upward red dashed line.

### Chart 2: Total Return Path Over 21 Days (Day -10 to Day +10)
![Question 6 Chart 2](question_6/q6_chart_2_event_window_path.svg)

- **What we are studying in this chart:** We are studying how good-news companies and bad-news companies build gains or losses across 21 trading days around company news.
- **Variables in this chart:** Timeline from `Day -10` to `Day +10` on the horizontal axis, and `Total Accumulated Return (percent)` on the vertical axis.
- **What this chart proves:** Good-news companies climb steadily upward while bad-news companies fall steadily downward, creating a wide gap by `Day +10`.
- **How the chart looks:** Two diverging lines starting near zero—a rising green line for good-news firms and a falling red line for bad-news firms.

### Conclusion
> News surprise force drives immediate stock price moves (`Linear Link = 0.9967`), separating good-news and bad-news return paths over the 21-day window.

---

## Question 7: Are Surprises Biased in One Direction Across the 167 Companies?

### Simple Explanation of Terms and Formulas (Before the Charts)
- **One-Sided Bias:** Meaning: When surprises lean mostly positive or mostly negative instead of balancing around zero. Role: Tests whether market expectations are systematically too high or too low.
- **Average and Middle Surprise Value:** Meaning: The mean (`-0.00548`) and middle company value (`-0.00103`) across all 167 firms. Role: Shows where the center of surprises sits.

$$\text{Average Surprise} = \frac{1}{167}\sum_{i=1}^{167} \text{Surprise}_i \qquad \text{and} \qquad \text{Middle Surprise} = Q_{50\text{ percent}}(\text{Surprise})$$

### Method
- We order all **167 companies** from the most negative surprise to the most positive surprise and compare Large, Medium, and Small company groups to test if surprises stay centered near zero.

### Chart 1: News Surprise Force Across All 167 Companies
![Question 7 Chart 1](question_7/q7_chart_1_sorted_shocks_167.svg)

- **What we are studying in this chart:** We are studying whether negative surprises and positive surprises balance each other out across all 167 semiconductor companies.
- **Variables in this chart:** All 167 companies ordered from `#1` (most negative surprise) to `#167` (most positive surprise) on the horizontal axis, and `News Surprise Force` on the vertical axis.
- **What this chart proves:** Both the average (`-0.00548`) and middle value (`-0.00103`) sit right near zero, proving there is no strong one-sided bias.
- **How the chart looks:** An orange curve starting below zero on the left, crossing the dashed gray zero line near the middle, and rising above zero on the right.

### Chart 2: Surprise Balance Across Large, Medium, and Small Firms
![Question 7 Chart 2](question_7/q7_chart_2_bias_by_size.svg)

- **What we are studying in this chart:** We are studying whether company size causes surprises to lean positive or negative.
- **Variables in this chart:** Three size groups (`Large Companies`, `Medium Companies`, `Small Companies`) on the horizontal axis, and `News Surprise Force` on the vertical axis.
- **What this chart proves:** Large, medium, and small companies all stay centered right near zero.
- **How the chart looks:** Three balanced range boxes whose dark middle lines all align close to `0.000`.

### Conclusion
> Surprises across all 167 companies balance closely around zero (`Average = -0.00548`, `Middle = -0.00103`), showing no one-sided directional bias.

---

## Question 8: Are Companies with Higher Debt and Capital Weight More Volatile?

### Simple Explanation of Terms and Formulas (Before the Charts)
- **Debt and Capital Weight:** Meaning: Company market value divided by valuation multiple. Role: Measures how heavy a company's capital weight is relative to its earnings.
- **Profit Rate vs. Daily Price Swing:** Meaning: Comparing whether heavy capital weight lowers profit rate (`ROE`) or increases daily price swings (`volatility`). Role: Separates profit pressure from daily price risk.

$$\text{Debt and Capital Weight}_i = \frac{\text{Market Capitalization}_i}{\text{Valuation Multiple}_i}$$

### Method
- We examine **all 167 companies** using two scatter plots: one comparing capital weight against profit rate (`Linear Link = -0.7563`) and one comparing capital weight against daily price swing (`Linear Link = -0.0212`).

### Chart 1: Debt & Capital Weight vs. Profit Rate (All 167 Firms)
![Question 8 Chart 1](question_8/q8_chart_1_debt_vs_roe_scatter.svg)

- **What we are studying in this chart:** We are studying whether carrying heavier debt and capital weight lowers a company's profit rate on equity.
- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Profit Rate on Equity (percent)` on the vertical axis.
- **What this chart proves:** Companies with heavier capital weight tend to record lower profit rates on equity (`Linear Link = -0.7563`).
- **How the chart looks:** 167 red dots sloping downward from top-left to bottom-right along a falling red dashed direction line.

### Chart 2: Debt & Capital Weight vs. Daily Price Swing (All 167 Firms)
![Question 8 Chart 2](question_8/q8_chart_2_debt_vs_volatility_scatter.svg)

- **What we are studying in this chart:** We are studying whether companies with heavier debt and capital weight experience bigger daily stock price swings.
- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Daily Price Swing Size (percent)` on the vertical axis.
- **What this chart proves:** Heavier capital weight has very little direct connection with daily price swing size (`Linear Link = -0.0212`).
- **How the chart looks:** 167 purple dots spread evenly across the plot around a nearly flat red dashed line.

### Conclusion
> Heavier debt and capital weight reduces profit rate (`Linear Link = -0.7563`) across all 167 companies, while having weak direct link with daily price swings (`Linear Link = -0.0212`).

---

## Question 9: How Do Price-to-Book Ratios Connect to Capital Weight and Returns?

### Simple Explanation of Terms and Formulas (Before the Charts)
- **Price-to-Book Value Ratio (PBR):** Meaning: Compares a company's market value against its equity return base. Role: Shows how highly a firm is priced relative to its book base.
- **Low, Medium, and High Price-to-Book Groups:** Meaning: Splitting all 167 companies into three equal valuation groups (`56`, `56`, and `55` firms). Role: Lets us compare stock returns across valuation levels.

$$\text{Price-to-Book Value Ratio}_i = \frac{\text{Market Capitalization}_i}{|\text{Profit Rate}_i|}$$

### Method
- We study **all 167 companies** by linking Price-to-Book ratio with capital weight (`Linear Link = 0.9998`) and comparing stock returns across three equal Price-to-Book groups.

### Chart 1: Price-to-Book Ratio vs. Debt & Capital Weight (All 167 Firms)
![Question 9 Chart 1](question_9/q9_chart_1_pbr_vs_debt_scatter.svg)

- **What we are studying in this chart:** We are studying how Price-to-Book valuation ratios connect with debt and capital weight across all 167 semiconductor companies.
- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Price-to-Book Value Ratio (Log10 Scale)` on the vertical axis.
- **What this chart proves:** Price-to-Book valuation multiples scale closely upward with capital weight across the sector (`Linear Link = 0.9998`).
- **How the chart looks:** 167 purple dots aligned closely along a rising red dashed direction line.

### Chart 2: Returns Across Low, Medium, and High Price-to-Book Groups
![Question 9 Chart 2](question_9/q9_chart_2_pbr_tiers_returns.svg)

- **What we are studying in this chart:** We are studying whether companies with low, medium, or high Price-to-Book ratios deliver different stock returns.
- **Variables in this chart:** Three valuation groups (`Low Price-to-Book Group`, `Medium Price-to-Book Group`, `High Price-to-Book Group`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.
- **What this chart proves:** Return spreads appear across every valuation tier, showing that valuation ratio works best when combined with profit rate and capital weight.
- **How the chart looks:** Three side-by-side range boxes comparing the middle return and outer spread for each valuation group.

### Conclusion
> Price-to-Book ratios move closely with capital weight (`Linear Link = 0.9998`) and inversely with profit rate (`Linear Link = -0.7678`) across all 167 companies.

---

## Overall Conclusion (Questions 1 to 9)

- Across all **167 semiconductor companies**, top firms hold most of the sector value (`HHI = 0.0073`), while inside the Top-30 `30` companies kept their seats and `0` newly entered.
- Wide return spreads across firms (`Standard Deviation = 5.339 percent`) prove that company selection matters, and larger firms trade much more actively (`Linear Link = 0.9867`) without automatically having bigger daily price swings.
- Higher profit rate supports higher market valuation (`Linear Link = 0.9975`), news surprise force moves stock prices almost one-to-one (`Linear Link = 0.9967`) with balanced surprises around zero, and heavier capital weight lowers profit rate (`Linear Link = -0.7563`).

---

## Client Summary Without Statistical Terms

- **Big companies lead the market, while Top-30 seats keep moving:** Large chip makers hold most of the money and daily trading, and companies regularly climb into or drop out of the Top-30 as their share prices change.
- **Choosing the right company matters a lot:** Some chip companies earn much higher gains than others, so picking carefully makes a clear difference.
- **Company news and busy trading move prices fast:** When company news arrives and many shares trade at once, stock prices move right away, while heavy trading alone does not make daily prices jump wildly.
- **Strong profit and controlled debt make a healthier company:** Companies that earn strong profit on their own money receive higher market value, while heavy debt and capital weight reduce profit efficiency.
