# FINAL PRESENTATION: EASY GUIDE TO ALL 167 SEMICONDUCTOR COMPANIES (QUESTIONS 1 TO 9)

Welcome! This presentation explains our study of **167 semiconductor companies** (companies that make computer chips used in phones, cars, computers, and AI). Everything is written in **very simple everyday English** so that even someone reading it for the very first time can understand every word, every term, and every chart.

---

## Question 1: Top-10 Semiconductor Companies and Their Rank Changes

### Easy Words and Terms Explained Before the Charts
- **Market Cap (Company Market Value):** Think of this as the total price tag of a company on the stock market. If one share costs `$10` and there are `1,000,000` shares, the company is worth `$10,000,000`. Bigger number means a bigger company.
- **Start Rank vs. End Rank:** Rank is simply a company's place in line from `#1` (the biggest company) down to `#167` (the smallest company). Start Rank is where the company stood at the beginning, and End Rank is where it stands at the end.
- **Rank Change:** If a company moves from `#15` to `#5`, it climbed up by `+10` places (good move up). If it moves from `#5` to `#12`, it dropped down by `-7` places (move down). `0` means it stayed in the exact same spot.
- **Stayed vs. Newly Entered vs. Dropped Out:** Among the Top-10 biggest companies, `Stayed` means companies that were in the Top-10 at the start and are still in the Top-10 at the end (`3` companies). `Newly Entered` means companies that were outside the Top-10 before and climbed inside (`7` companies). `Dropped Out` means companies that used to be in the Top-10 and fell out (`7` companies).

### Chart 1: Top-10 Companies (Stayed vs. New vs. Dropped)
![Question 1 Chart 1](2-natijalar/question_1/q1_bar_1_top10_turnover.svg)

- **What we are studying:** We want to see how often the 10 biggest chip companies stay the same or change over time.
- **Variables in this chart:** On the bottom we have three groups (`Stayed in Top-10`, `Newly Entered Top-10`, `Dropped Out of Top-10`), and on the left side we count how many companies are in each group (out of 10).
- **What this chart proves:** Top chip companies do not stay frozen forever—new companies can break into the Top-10 while others slip out.
- **How the chart looks:** You see three vertical bars side by side: a blue bar for companies that stayed, a green bar for companies that newly entered, and a red bar for companies that dropped out, with the exact count written right above each bar.

### Chart 2: Top-10 Companies Rank Change
![Question 1 Chart 2](2-natijalar/question_1/q1_bar_2_top10_rank_changes.svg)

- **What we are studying:** We look closely at each Top-10 company to see how many spots up or down it moved.
- **Variables in this chart:** Each row on the left names one Top-10 company with its start and end rank, and the horizontal axis shows how many ranks it moved up or down.
- **What this chart proves:** Even among the biggest chip makers, companies constantly overtake each other or fall a few spots behind.
- **How the chart looks:** A vertical zero line sits in the middle; green bars stretch to the right when a company moved up, red bars stretch to the left when a company moved down, and blue dots mark companies with zero change.

- **Stayed in Top-10 (3):** Company 164, Company 160, Company 159
- **Newly Entered Top-10 (7):** Company 167 (#69 -> #1), Company 166 (#38 -> #2), Company 165 (#17 -> #3), Company 163 (#104 -> #5), Company 162 (#51 -> #6), Company 161 (#30 -> #7), Company 158 (#79 -> #10)
- **Dropped Out of Top-10 (7):** Company 155 (#4 -> #13), Company 151 (#5 -> #17), Company 150 (#6 -> #18), Company 146 (#7 -> #22), Company 141 (#8 -> #27), Company 137 (#9 -> #31), Company 132 (#10 -> #36)

---

## Question 2: Did Return Differences Across All 167 Companies Widen or Narrow?

### Easy Words and Terms Explained Before the Charts
- **Stock Return:** If you buy a stock for `$100` and later it is worth `$112`, your return is `+12%` (a gain). If it drops to `$95`, your return is `-5%` (a loss).
- **Equal-Weighted Average:** Imagine putting all 167 companies in a fair line where every company gets one equal vote, no matter how big or small it is, and then taking the average return.
- **Size-Weighted Average (Capital-Weighted Average):** Here, giant companies count more than tiny companies because giant companies hold much more money in the market.
- **Return Spread (Dispersion / Standard Deviation / Middle Spread):** Imagine a classroom where one student gets `100%` and another gets `20%`—the gap between them is wide. Return spread tells us whether all chip stocks earn similar returns or whether winners and losers are far apart.
- **Size Tiers (Large, Medium, Small Companies):** Splitting all 167 companies into three size groups so we can compare big chip makers against medium and smaller ones.

### Chart 1: Return Line Across All 167 Companies
![Question 2 Chart 1](2-natijalar/question_2/q2_chart_1_all_167_returns.svg)

- **What we are studying:** We line up all 167 chip companies from the lowest return on the left to the highest return on the right to see the full picture of gains and losses.
- **Variables in this chart:** Companies `#1` to `#167` (sorted from lowest to highest return) on the bottom axis, and `Company Return (percent)` on the left axis.
- **What this chart proves:** There is a big gap between weak stocks on the left and strong stocks on the right, showing that picking the right chip company matters a lot.
- **How the chart looks:** A smooth line climbs upward from left to right across the chart, passing across flat average reference lines so you can see which companies beat the average.

### Chart 2: Return Spread Across Large, Medium, and Small Companies
![Question 2 Chart 2](2-natijalar/question_2/q2_chart_2_size_tiers_returns.svg)

- **What we are studying:** We check whether big return gaps happen only in small companies or in large and medium companies too.
- **Variables in this chart:** Three size groups (`Large Companies`, `Medium Companies`, `Small Companies`) along the bottom, and `Company Return (percent)` along the vertical axis.
- **What this chart proves:** Wide return differences exist across size groups, meaning size alone does not guarantee the same return for every company.
- **How the chart looks:** Three side-by-side columns with a shaded box showing where the middle half of companies sit, a dark line showing the middle company, and vertical lines showing the outer spread.

---

## Question 3: How Strongly Do the 167 Semiconductor Companies Move Together?

### Easy Words and Terms Explained Before the Charts
- **Trading Volume (Daily Shares Traded):** How many shares of a company are bought and sold in a single day. High volume means lots of people are trading that stock actively.
- **Log10 Scale:** When numbers range from a few thousand to billions, a `Log10` scale squeezes them onto an even, readable ruler so giant and smaller companies fit clearly on one chart.
- **Trend Line (Average Direction Line):** A straight dashed guide line drawn through the cloud of dots to show the general direction—going up means when one goes up, the other usually goes up too.
- **Trading Tier (High, Medium, Low Trading Groups):** Grouping all 167 companies into busy stocks (high trading), normal stocks (medium trading), and quieter stocks (low trading).

### Chart 1: Company Size vs. Daily Trading Activity
![Question 3 Chart 1](2-natijalar/question_3/q3_chart_1_scatter_size_volume.svg)

- **What we are studying:** We check whether bigger chip companies also have heavier daily buying and selling of their shares.
- **Variables in this chart:** `Company Size (Log10 Market Value)` on the horizontal axis and `Daily Trading Activity (Log10 Shares Traded)` on the vertical axis.
- **What this chart proves:** Bigger semiconductor companies generally have higher daily trading volume, making them easier to buy and sell quickly.
- **How the chart looks:** Each dot represents one company, and the dots tend to rise from bottom-left to top-right following the upward dashed trend line.

### Chart 2: Returns Across High, Medium, and Low Trading Groups
![Question 3 Chart 2](2-natijalar/question_3/q3_chart_2_liquidity_tiers_returns.svg)

- **What we are studying:** We compare stock returns between heavily traded companies, medium-traded companies, and lightly traded companies.
- **Variables in this chart:** Three trading groups (`High Trading Group`, `Medium Trading Group`, `Low Trading Group`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.
- **What this chart proves:** Active trading happens across companies with different return outcomes, so busy trading alone does not promise a positive return.
- **How the chart looks:** Three vertical range boxes placed side by side, each marking its middle return line and spread.

---

## Question 4: What Happens After a Sharp Volume Jump Across the 167 Companies?

### Easy Words and Terms Explained Before the Charts
- **Sharp Volume Spike (Unusually High Trading Jump):** When a stock's trading jumps way above its normal level (more than `1.5` standard deviations above the average).
- **Price Volatility (Daily Price Swing Size):** How much a stock price bounces up and down. High volatility means bumpy, fast price swings; low volatility means calmer price moves.
- **Trading Volume Curve:** All 167 companies ordered from lowest trading volume to highest trading volume so we can see where the jump happens.

### Chart 1: Daily Trading Activity vs. Daily Price Swing
![Question 4 Chart 1](2-natijalar/question_4/q4_chart_1_volume_vs_volatility.svg)

- **What we are studying:** We want to see if companies with higher daily trading volume always have bigger daily price swings.
- **Variables in this chart:** `Daily Trading Activity (Log10 Shares Traded)` on the bottom axis and `Daily Price Swing Size (percent)` on the side axis.
- **What this chart proves:** Higher trading volume does not automatically force huge daily price swings—some busy stocks stay relatively steady.
- **How the chart looks:** Dots are spread across the plot with a relatively flat dashed line running through them.

### Chart 2: Daily Trading Activity Line Across All 167 Companies
![Question 4 Chart 2](2-natijalar/question_4/q4_chart_2_sorted_volume_167.svg)

- **What we are studying:** We look at how trading volume rises across all 167 companies and how many cross the high-volume jump line.
- **Variables in this chart:** All 167 companies ordered from `#1` (lowest trading) to `#167` (highest trading) on the horizontal axis, and `Daily Trading Activity` on the vertical axis.
- **What this chart proves:** Only a smaller group of companies crosses above the high-volume jump line, showing extreme volume bursts stand out from normal trading.
- **How the chart looks:** A rising curve crosses a horizontal red threshold line near the top-right end.

---

## Question 5: Do More Profitable Companies Receive Higher Market Valuation?

### Easy Words and Terms Explained Before the Charts
- **ROE (Profit Rate on Equity):** Tells you how much profit a company makes using the money put in by its owners/shareholders. Higher ROE means the company is good at turning money into profit.
- **Valuation / PE Ratio (Price-to-Earnings Multiple):** Tells you how much investors are willing to pay for `$1` of a company's profit. A higher multiple means investors expect strong future growth.

### Chart 1: Company Profit Rate vs. Market Price Multiple
![Question 5 Chart 1](2-natijalar/question_5/q5_chart_1_roe_vs_pe_scatter.svg)

- **What we are studying:** We check whether companies that earn stronger profit rates also get higher valuation multiples from investors.
- **Variables in this chart:** `Profit Rate on Equity (percent)` on the horizontal axis and `Market Price-to-Earnings Multiple` on the vertical axis.
- **What this chart proves:** Profitable performance connects positively with how investors value a company in the market.
- **How the chart looks:** Dots slope upward from left to right along a rising dashed trend line.

### Chart 2: Profit Rate Line Across All 167 Companies
![Question 5 Chart 2](2-natijalar/question_5/q5_chart_2_sorted_roe_167.svg)

- **What we are studying:** We compare the profit rate of every single chip company from lowest to highest.
- **Variables in this chart:** All 167 companies ordered from `#1` to `#167` on the horizontal axis, and `Profit Rate on Equity (percent)` on the vertical axis.
- **What this chart proves:** Profitability varies widely across the 167 companies, separating strong earners from weaker ones.
- **How the chart looks:** A continuous curve rises from left to right across all companies.

---

## Question 6: How Quickly and Strongly Do Prices React After Company News?

### Easy Words and Terms Explained Before the Charts
- **Reaction Shock (News Surprise Force):** Combines a stock's return and trading activity (`Return x Log10 Volume`) to measure how strong the market's reaction is when surprise news hits.
- **Cumulative Return Path (Total Return Path):** Adds up returns day by day from `Day -10` (10 days before an event) to `Day +10` (10 days after an event) so we can trace the full journey.

### Chart 1: News Surprise Force vs. Stock Return
![Question 6 Chart 1](2-natijalar/question_6/q6_chart_1_shock_vs_return_scatter.svg)

- **What we are studying:** We see how closely a news reaction shock lines up with the stock's return.
- **Variables in this chart:** `News Surprise Force` on the horizontal axis and `Stock Return (percent)` on the vertical axis.
- **What this chart proves:** Stronger positive or negative news shocks line up directly with stronger stock returns.
- **How the chart looks:** Dots form a tight upward diagonal pattern along the dashed line.

### Chart 2: Total Return Path Over 21 Days (Day -10 to Day +10)
![Question 6 Chart 2](2-natijalar/question_6/q6_chart_2_event_window_path.svg)

- **What we are studying:** We compare the 21-day return path of positive-surprise companies against negative-surprise companies.
- **Variables in this chart:** Days from `Day -10` to `Day +10` on the horizontal axis, and `Total Accumulated Return (percent)` on the vertical axis.
- **What this chart proves:** Positive-reaction and negative-reaction groups separate clearly over time, showing lasting direction around events.
- **How the chart looks:** Two lines start near zero and pull apart—one trending upward (green) and one trending downward (red).

---

## Question 7: Are Surprises Biased in One Direction Across the 167 Companies?

### Easy Words and Terms Explained Before the Charts
- **Directional Bias (One-Sided Lean):** Checks whether surprises mostly lean positive (above zero) or mostly lean negative (below zero), instead of balancing evenly around zero.
- **Mean vs. Median:** The `Mean` is the regular average of all numbers, while the `Median` is the exact middle value when all numbers are lined up from smallest to largest.

### Chart 1: News Surprise Force Across All 167 Companies
![Question 7 Chart 1](2-natijalar/question_7/q7_chart_1_sorted_shocks_167.svg)

- **What we are studying:** We check whether surprises across all 167 companies sit mostly above zero, below zero, or balanced near zero.
- **Variables in this chart:** All 167 companies ordered from most negative (`#1`) to most positive (`#167`) on the horizontal axis, and `News Surprise Force` on the vertical axis.
- **What this chart proves:** Surprises span both negative and positive sides and stay centered close to zero overall rather than being locked in one extreme direction.
- **How the chart looks:** A curve rises from negative values on the left, crosses the zero line, and reaches positive values on the right.

### Chart 2: Surprise Balance Across Large, Medium, and Small Firms
![Question 7 Chart 2](2-natijalar/question_7/q7_chart_2_bias_by_size.svg)

- **What we are studying:** We check whether large, medium, and small companies show different surprise balance.
- **Variables in this chart:** Three size groups (`Large Companies`, `Medium Companies`, `Small Companies`) on the horizontal axis, and `News Surprise Force` on the vertical axis.
- **What this chart proves:** All three company size groups stay centered near zero with similar middle balance.
- **How the chart looks:** Three side-by-side range boxes with middle lines sitting near zero.

---

## Question 8: Are Companies with Higher Debt and Capital Weight More Volatile?

### Easy Words and Terms Explained Before the Charts
- **Debt and Capital Weight (Valuation Load):** Measures how heavy a company's market value is compared to its valuation multiple (`Market Cap / PE Ratio`). Heavier capital load means more financial weight to support.
- **Profit Rate vs. Price Volatility:** Compares whether heavier capital weight goes along with lower profit rate (`ROE`) or bigger daily price swings (`volatility`).

### Chart 1: Debt & Capital Weight vs. Profit Rate
![Question 8 Chart 1](2-natijalar/question_8/q8_chart_1_debt_vs_roe_scatter.svg)

- **What we are studying:** We check if companies with heavier debt and capital weight tend to have lower or higher profit rates.
- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Profit Rate on Equity (percent)` on the vertical axis.
- **What this chart proves:** Heavier capital weight is linked with lower profit rates on equity across the companies.
- **How the chart looks:** Dots slope downward from top-left to bottom-right along a falling dashed line.

### Chart 2: Debt & Capital Weight vs. Daily Price Swing
![Question 8 Chart 2](2-natijalar/question_8/q8_chart_2_debt_vs_volatility_scatter.svg)

- **What we are studying:** We check whether heavier debt and capital weight makes daily stock price swings larger.
- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Daily Price Swing Size (percent)` on the vertical axis.
- **What this chart proves:** Capital weight has little direct link with daily price swing size.
- **How the chart looks:** Dots are spread out with a nearly flat dashed trend line.

---

## Question 9: How Do Price-to-Book Ratios Connect to Capital Weight and Returns?

### Easy Words and Terms Explained Before the Charts
- **Price-to-Book Ratio (PBR):** Compares a company's market value to its book value base—it shows whether investors pay a high or low price relative to the company's accounting base.
- **PBR Tiers (Low, Medium, High Groups):** Dividing all 167 companies into three groups from lowest Price-to-Book ratio to highest Price-to-Book ratio.

### Chart 1: Price-to-Book Ratio vs. Debt & Capital Weight
![Question 9 Chart 1](2-natijalar/question_9/q9_chart_1_pbr_vs_debt_scatter.svg)

- **What we are studying:** We see how Price-to-Book ratio connects with debt and capital weight across all 167 companies.
- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Price-to-Book Value Ratio (Log10 Scale)` on the vertical axis.
- **What this chart proves:** Companies with higher capital weight also show higher Price-to-Book multiples.
- **How the chart looks:** Dots climb upward from bottom-left to top-right along a rising dashed line.

### Chart 2: Returns Across Low, Medium, and High Price-to-Book Groups
![Question 9 Chart 2](2-natijalar/question_9/q9_chart_2_pbr_tiers_returns.svg)

- **What we are studying:** We compare stock returns across low, medium, and high Price-to-Book company groups.
- **Variables in this chart:** Three valuation groups (`Low Price-to-Book Group`, `Medium Price-to-Book Group`, `High Price-to-Book Group`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.
- **What this chart proves:** All three valuation groups show wide return spreads, so valuation ratio should be read together with profitability and risk.
- **How the chart looks:** Three side-by-side range boxes showing the middle return and spread for each group.

---

## Simple Wrap-Up for Any Reader

- **Big companies carry big weight, but rankings still move:** Top semiconductor firms hold huge market value and active trading, yet Top-10 spots and ranks still shift over time.
- **Returns differ widely across companies:** Because winners and losers are spread apart across size and valuation groups, choosing specific companies matters.
- **Profit and news reactions matter:** Higher profit rates support valuation, while news shocks move prices directly and heavier capital load weighs on profit rates.
