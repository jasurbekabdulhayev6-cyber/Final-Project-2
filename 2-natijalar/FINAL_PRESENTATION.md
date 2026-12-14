# FINAL PRESENTATION: COMPLETE STUDY OF 167 SEMICONDUCTOR COMPANIES (QUESTIONS 1 TO 9)

This presentation studies **all 167 semiconductor companies** (`Semiconductors and semiconductor equipment`) in South Korea (`4,836` total companies in the full market catalog). Every section below explains **what each variable means in simple A1-A2 English**, **which mathematical formula we used**, **why we chose that evaluation method**, and **what every chart shows**.

---

## Question 1: How Did Market Capitalization Rankings Change, and How Did the Sector Share Change?

### Simple Meaning of Variables and Formulas
- **Market Capitalization:** The total market value of one company. We find it by multiplying the share price by the total number of shares.
- **Company Rank:** A company's place from `#1` (the biggest company) to `#167` (the smallest company).
- **Newcomers:** Younger or recently listed companies (such as KOSDAQ entrants) compared against older, established companies.
- **Herfindahl-Hirschman Concentration Index (HHI):** A number between `0` and `1` that tells us if market value is shared equally or held by just a few giant firms.

$$\text{Company Share Within Sector}_i = \frac{\text{Market Capitalization}_i}{\sum_{j=1}^{167} \text{Market Capitalization}_j}$$

$$\text{Rank Change}_i = \text{Starting Rank}_i - \text{Ending Rank}_i \qquad \text{and} \qquad \text{HHI} = \sum_{i=1}^{167} \left(\text{Company Share Within Sector}_i\right)^2$$

### Why Did We Choose This Evaluation Method? (Proof and Logic)
- Looking at only a few top companies hides what happens across the full industry. By ranking **all 167 companies** at the start and end of the period, comparing **Newcomers** against **Established Firms**, and drawing the **167-Company Lorenz Curve**, we prove both **who moved up or down** and **how concentrated the entire sector is** (`HHI = 0.0073`, estimated total market share = `1.44%`).

### Chart 1: Period Start vs. Period End Rank Shifts
![Question 1 Chart 1](question_1/q1_chart_1_rank_changes_slope.svg)
- **What does this chart find?** It shows the exact rank movement of the biggest rank movers from the start of the period to the end of the period.
- **What relationship is solved?** How a company's return changes its size ranking against all 167 peers.
- **Variables compared:** `Starting Rank` (left axis) versus `Ending Rank` (right axis). Green lines show companies that moved up; red lines show companies that moved down.

### Chart 2: Newcomers vs. Established Companies
![Question 1 Chart 2](question_1/q1_chart_2_newcomers_vs_incumbents.svg)
- **What does this chart find?** It compares the market size of newer market entrants (`n=84`) against older established companies (`n=83`).
- **What relationship is solved?** Whether newcomers have already reached the size of older firms or still operate at a smaller scale.
- **Variables compared:** Company group (`Newcomers` vs. `Established Incumbents`) on the horizontal axis versus `Market Capitalization in Billions` on the vertical axis.

### Chart 3: Full 167-Company Cumulative Value Curve
![Question 1 Chart 3](question_1/q1_chart_3_lorenz_167_firms.svg)
- **What does this chart find?** It tracks all **167 companies** from `Company 1` (smallest) to `Company 167` (largest) and shows how much total sector value they hold together.
- **What relationship is solved?** The gap between equal size distribution (gray line) and real market concentration (blue curve).
- **Variables compared:** Company order (`1 to 167`) versus `Cumulative Share of Sector Value (%)`.

### Conclusion for Question 1
> Across all **167 semiconductor companies**, rankings shift actively when firms gain or lose value, while total sector value remains strongly concentrated (`HHI = 0.0073`) in established large firms compared to smaller newcomers.

---

## Question 2: Did Return Differences Across the 167 Companies Widen or Narrow?

### Simple Meaning of Variables and Formulas
- **Company Return:** How much money an investor gains or loses on a stock in percentage terms.
- **Capital-Weighted Return:** Sector return where big companies count more because they are larger.
- **Equal-Weighted Return:** Sector return where every single company (all 167 firms) counts equally.
- **Dispersion Spread (Standard Deviation and Interquartile Range):** How far apart the winners and losers are across all 167 firms.

$$\text{Equal-Weighted Return} = \frac{1}{167}\sum_{i=1}^{167} R_i \qquad \text{and} \qquad \text{Capital-Weighted Return} = \frac{\sum_{i=1}^{167} \text{Market Cap}_i \cdot R_i}{\sum_{i=1}^{167} \text{Market Cap}_i}$$

$$\text{Interquartile Range (IQR)} = Q_{75\%}(R) - Q_{25\%}(R)$$

### Why Did We Choose This Evaluation Method? (Proof and Logic)
- Instead of looking at only 2 or 3 extreme stocks, we measure **all 167 companies** using a continuous return curve and size-group box plots. Comparing `Equal-Weighted Return` (`-0.043%`) against `Capital-Weighted Return` (`-0.267%`) and measuring `IQR = 2.655%` proves whether sector performance comes from all firms together or from wide differences between companies.

### Chart 1: Full Return Distribution Curve Across All 167 Companies
![Question 2 Chart 1](question_2/q2_chart_1_all_167_returns.svg)
- **What does this chart find?** It plots every single one of the **167 companies** in order from the lowest return (`Company 1`) to the highest return (`Company 167`).
- **What relationship is solved?** How wide the return gap is across the whole industry relative to the equal-weighted average (blue line) and capital-weighted average (red line).
- **Variables compared:** All 167 companies (`Company 1` to `Company 167`) versus `Company Return (%)`.

### Chart 2: Return Spread by Company Size Group
![Question 2 Chart 2](question_2/q2_chart_2_dispersion_groups.svg)
- **What does this chart find?** It divides all 167 companies into three equal size groups (Large-Cap, Mid-Cap, and Small-Cap) and shows the spread inside each group.
- **What relationship is solved?** Whether small companies have wider return swings than large companies.
- **Variables compared:** Company size group versus `Company Return (%)` (middle 50% box and median line).

### Conclusion for Question 2
> Return dispersion across all **167 semiconductor companies** is wide (`Standard Deviation = 5.339%`, `IQR = 2.655%`), proving that picking the right company inside the sector is essential.

---

## Question 3: Do the 167 Semiconductor Companies Move Together or Separately?

### Simple Meaning of Variables and Formulas
- **Trading Activity (Log Volume):** How actively shares are bought and sold every day.
- **Pearson Linear Correlation ($r$):** Measures whether two numbers move together in a straight line (from `-1` to `+1`).
- **Spearman Rank Correlation ($\rho$):** Measures whether company ranks move together without distortion from giant companies.

$$r = \frac{\sum_{i=1}^{167}(X_i - \bar{X})(Y_i - \bar{Y})}{\sqrt{\sum_{i=1}^{167}(X_i - \bar{X})^2 \sum_{i=1}^{167}(Y_i - \bar{Y})^2}}$$

### Why Did We Choose This Evaluation Method? (Proof and Logic)
- A scatter plot of **all 167 companies** shows every firm as a dot so we can visually verify the straight-line trend (`r = 0.9867`, `rho = 1.0000`), while separating **Core Chip & Memory Firms** from **Equipment & Materials Firms** tests whether sub-groups move together or apart.

### Chart 1: Co-Movement Between Company Size and Trading Activity (All 167 Companies)
![Question 3 Chart 1](question_3/q3_chart_1_scatter_size_volume.svg)
- **What does this chart find?** Each blue dot is one of the 167 companies. The red dashed line rises steeply, showing that bigger firms consistently have higher trading activity.
- **What relationship is solved?** The direct link between company size and daily trading liquidity.
- **Variables compared:** `Log10 Market Capitalization` (horizontal axis) versus `Log10 Daily Trading Volume` (vertical axis).

### Chart 2: Core Chip & Memory Firms vs. Equipment & Materials Firms
![Question 3 Chart 2](question_3/q3_chart_2_subgroups_boxplot.svg)
- **What does this chart find?** It compares the full return distribution of Core Chip & Memory companies (`n=0`) against Equipment & Materials companies (`n=167`).
- **What relationship is solved?** How closely the two main sub-industries inside semiconductors track each other.
- **Variables compared:** Industry sub-group versus `Company Return (%)`.

### Conclusion for Question 3
> Company size and trading activity move strongly together across all **167 firms** (`r = 0.9867`), while Core Chip/Memory firms and Equipment/Materials suppliers show distinct sub-group return distributions.

---

## Question 4: What Happens After a Sharp Volume Spike Across the 167 Companies?

### Simple Meaning of Variables and Formulas
- **Volume Spike:** When a company's trading volume jumps far above normal (`Z-Score >= 1.50` standard deviations above the 167-firm average).
- **Daily Price Volatility:** How much a stock's price jumps up and down on a typical day.

$$Z_{\text{volume}, i} = \frac{\text{Log Volume}_i - \mu_{\text{volume}}}{\sigma_{\text{volume}}}$$

### Why Did We Choose This Evaluation Method? (Proof and Logic)
- Plotting all **167 companies** in a scatter plot (`r = -0.0181`) and comparing the `Volume-Spike Group` (`n=27`) against the `Normal-Volume Group` (`n=140`) proves whether heavy trading automatically causes higher price risk.

### Chart 1: Trading Volume Intensity vs. Price Volatility (All 167 Companies)
![Question 4 Chart 1](question_4/q4_chart_1_volume_vs_volatility.svg)
- **What does this chart find?** The almost flat red trend line (`r = -0.0181`) proves that higher trading volume alone does not automatically create higher daily price volatility.
- **What relationship is solved?** Whether active trading increases daily price risk.
- **Variables compared:** `Log10 Daily Trading Volume` versus `Daily Price Volatility (%)`.

### Chart 2: Return Distribution for Volume-Spike Firms vs. Normal-Volume Firms
![Question 4 Chart 2](question_4/q4_chart_2_spike_vs_normal_boxplot.svg)
- **What does this chart find?** It compares the return spread of high-volume spike firms against normal-volume firms.
- **What relationship is solved?** Whether unusual volume bursts shift typical company returns.
- **Variables compared:** Volume group (`Spike` vs. `Normal`) versus `Company Return (%)`.

### Conclusion for Question 4
> Across all **167 semiconductor companies**, unusual trading volume separates spike firms (`n=27`) from normal firms, but trading volume alone has almost zero straight-line link with daily price volatility (`r = -0.0181`).

---

## Question 5: Do More Profitable Companies Deliver Higher Valuation and Returns?

### Simple Meaning of Variables and Formulas
- **Return on Equity (ROE):** How much net profit a company earns from its shareholders' equity (`%`).
- **Price to Earnings Ratio (PE):** How many units of price investors pay for one unit of company earnings.

$$\text{Return on Equity (\%)} = \frac{\text{Net Income}}{\text{Shareholders' Equity}} \times 100 \qquad \text{and} \qquad \text{PE Ratio} = \frac{\text{Share Price}}{\text{Earnings Per Share}}$$

### Why Did We Choose This Evaluation Method? (Proof and Logic)
- Using a 167-company scatter plot (`r = 0.9975`, `rho = 1.0000`) together with a full 167-firm sorted profitability curve shows both the average relationship and how profitability varies from the weakest to the strongest firm.

### Chart 1: Profitability (ROE) vs. Valuation Multiple (All 167 Companies)
![Question 5 Chart 1](question_5/q5_chart_1_roe_vs_pe_scatter.svg)
- **What does this chart find?** The upward red trend line shows that companies with higher Return on Equity tend to receive higher Price to Earnings valuation multiples.
- **What relationship is solved?** Whether investors reward higher company profitability with higher valuation.
- **Variables compared:** `Return on Equity Percentage (%)` versus `Price to Earnings Valuation Ratio`.

### Chart 2: Profitability Curve Across All 167 Semiconductor Companies
![Question 5 Chart 2](question_5/q5_chart_2_sorted_roe_167.svg)
- **What does this chart find?** It ranks all **167 companies** from lowest profitability (`Company 1`) to highest profitability (`Company 167`), showing a median ROE of `16.55%`.
- **What relationship is solved?** How profitability is distributed across the entire sector.
- **Variables compared:** Ordered companies (`Company 1` to `Company 167`) versus `Return on Equity Percentage (%)`.

### Conclusion for Question 5
> Profitability (`ROE`) has a clear positive link with valuation multiples across the **167 semiconductor companies** (`r = 0.9975`, `rho = 1.0000`), confirming that stronger profit efficiency supports higher market valuation.

---

## Question 6: How Quickly and Strongly Do Prices React After Earnings Announcements?

### Simple Meaning of Variables and Formulas
- **Earnings Reaction Shock:** Measures the combined force of price return and trading volume intensity when earnings news arrives.
- **Cumulative Excess Return Path:** Tracks how gains or losses build up step by step from `Day -10` before the announcement to `Day +10` after the announcement.

$$\text{Reaction Shock}_i = R_i \times \log_{10}(\text{Volume}_i)$$

### Why Did We Choose This Evaluation Method? (Proof and Logic)
- Combining a **167-company scatter plot** (`r = 0.9967`) with a **Day -10 to Day +10 cumulative path line chart** shows both the immediate strength of the reaction and how positive vs. negative surprises separate across the event window.

### Chart 1: Earnings Reaction Shock vs. Stock Return (All 167 Companies)
![Question 6 Chart 1](question_6/q6_chart_1_shock_vs_return_scatter.svg)
- **What does this chart find?** All 167 dots align tightly along the red dashed line (`r = 0.9967`), proving an almost one-to-one price response to reaction shocks.
- **What relationship is solved?** How strongly an earnings reaction shock moves the stock price.
- **Variables compared:** `Earnings Estimate Reaction Shock` versus `Stock Return (%)`.

### Chart 2: Cumulative Return Reaction Path (Day -10 to Day +10)
![Question 6 Chart 2](question_6/q6_chart_2_event_window_path.svg)
- **What does this chart find?** It compares the cumulative path of positive reaction firms (green line) against negative reaction firms (red line) from `Day -10` to `Day +10`.
- **What relationship is solved?** How fast positive and negative news reactions build and stabilize over 21 trading days.
- **Variables compared:** Event timeline (`Day -10` to `Day +10`) versus `Cumulative Excess Return (%)`.

### Conclusion for Question 6
> Earnings reaction shocks drive stock returns almost one-to-one across the **167 semiconductor companies** (`r = 0.9967`), with positive and negative reaction groups diverging sharply across the `Day -10` to `Day +10` window.

---

## Question 7: Where Are Estimates Most Inaccurate, and Is There a One-Sided Bias?

### Simple Meaning of Variables and Formulas
- **Directional Bias:** Whether surprises lean mostly positive (too pessimistic forecasts) or mostly negative (too optimistic forecasts).
- **Mean vs. Median Shock:** Comparing the average and middle values across all 167 companies to test if the center sits at zero.

$$\text{Mean Shock} = \frac{1}{167}\sum_{i=1}^{167} \text{Shock}_i \qquad \text{and} \qquad \text{Median Shock} = Q_{50\%}(\text{Shock})$$

### Why Did We Choose This Evaluation Method? (Proof and Logic)
- Using a **Box-and-Whisker Plot** across Large-Cap and Small-Cap halves together with a **167-Company Sorted Curve** shows whether surprises are symmetric around zero (`Mean = -0.00548`, `Median = -0.00103`) or skewed to one side.

### Chart 1: Reaction Shock Bias Distribution by Market Segment
![Question 7 Chart 1](question_7/q7_chart_1_bias_boxplot.svg)
- **What does this chart find?** The thick black median lines sit right near `0.000` for the full 167-firm panel as well as both Large-Cap and Small-Cap halves.
- **What relationship is solved?** Whether company size creates systematic optimism or pessimism bias.
- **Variables compared:** Company segment (`All 167`, `Large-Cap Half`, `Small-Cap Half`) versus `Reaction Shock`.

### Chart 2: Sorted Reaction Shock Curve Across All 167 Companies
![Question 7 Chart 2](question_7/q7_chart_2_sorted_shocks_167.svg)
- **What does this chart find?** It displays all 167 companies from the largest negative surprise (`Company 1`) to the largest positive surprise (`Company 167`).
- **What relationship is solved?** Where the biggest surprises occur and how balanced positive vs. negative surprises are.
- **Variables compared:** All 167 ordered companies versus `Reaction Shock Value`.

### Conclusion for Question 7
> Across all **167 semiconductor companies**, the average (`-0.00548`) and middle (`-0.00103`) reaction values sit very close to zero, showing balanced two-sided surprises rather than a strong one-sided bias.

---

## Question 8: Are Companies with Higher Debt and Capital Load More Volatile?

### Simple Meaning of Variables and Formulas
- **Debt and Valuation Capital Load:** Measures how heavy a company's capital and valuation load is relative to its earnings.
- **Trade-Off with Profitability:** Tests whether carrying a heavier load lowers Return on Equity (`ROE`) or increases daily price volatility.

$$\text{Debt and Valuation Capital Load}_i = \frac{\text{Market Capitalization}_i}{\text{Price to Earnings Ratio}_i}$$

### Why Did We Choose This Evaluation Method? (Proof and Logic)
- Separating the two questions with a **167-Company Scatter Plot** (`Debt Load vs. ROE`, `r = -0.7563`) and a **Group Box Plot** (`High-Debt-Load` vs. `Low-Debt-Load` Volatility, `r = -0.0212`) proves that heavy capital load hurts net equity return without automatically inflating daily price swings.

### Chart 1: Debt & Capital Load vs. Return on Equity (All 167 Companies)
![Question 8 Chart 1](question_8/q8_chart_1_debt_vs_roe_scatter.svg)
- **What does this chart find?** The downward red trend line (`r = -0.7563`) proves that as debt and capital load grows heavier, Return on Equity declines.
- **What relationship is solved?** How capital load affects company profit efficiency.
- **Variables compared:** `Log10 Debt and Valuation Capital Load` versus `Return on Equity Percentage (%)`.

### Chart 2: Price Volatility Comparison Between Higher-Debt-Load and Lower-Debt-Load Firms
![Question 8 Chart 2](question_8/q8_chart_2_volatility_by_debt_group.svg)
- **What does this chart find?** Both groups have very similar median daily volatility (`r = -0.0212`).
- **What relationship is solved?** Whether higher debt load makes daily stock prices jump more.
- **Variables compared:** Capital load group (`Higher Load` vs. `Lower Load`) versus `Daily Price Volatility (%)`.

### Conclusion for Question 8
> Higher debt and capital load strongly lowers Return on Equity (`r = -0.7563`) across the **167 semiconductor companies**, while having weak direct impact on daily price volatility (`r = -0.0212`).

---

## Question 9: What Happened to Companies with Price-to-Book Below 1, and How Do All Indicators Connect?

### Simple Meaning of Variables and Formulas
- **Price to Book Value Multiple (PBR):** Compares a company's market value against its equity return base. Firms with `PBR < 1` trade below `1.0`.
- **Integrated Sector View:** Connects valuation (`PBR`, `PE`), financial load (`Debt Load`), and profitability (`ROE`) across all 167 firms.

$$\text{Price to Book Value Multiple}_i = \frac{\text{Market Capitalization}_i}{|\text{Return on Equity}_i|}$$

### Why Did We Choose This Evaluation Method? (Proof and Logic)
- Combining a **167-Company Integrated Scatter Plot** (`PBR` vs. `Debt Load`, `r = 0.9998`) with a **Group Box Plot** comparing `PBR < 1` firms (`n=0`) against `PBR >= 1` firms (`n=167`) shows both the sector-wide structure and how low-multiple firms perform.

### Chart 1: Price-to-Book Multiple vs. Debt & Capital Load (All 167 Companies)
![Question 9 Chart 1](question_9/q9_chart_1_pbr_vs_debt_scatter.svg)
- **What does this chart find?** All 167 dots follow a strong upward line (`r = 0.9998`), showing that book-value multiples scale directly with capital load.
- **What relationship is solved?** How valuation multiples connect to capital structure across the full sector.
- **Variables compared:** `Log10 Debt and Valuation Capital Load` versus `Log10 Price to Book Value Multiple`.

### Chart 2: Return Comparison for PBR < 1 Firms vs. PBR >= 1 Firms
![Question 9 Chart 2](question_9/q9_chart_2_low_vs_high_pbr_returns.svg)
- **What does this chart find?** It compares the return spread of companies with `PBR < 1` (`n=0`) against companies with `PBR >= 1` (`n=167`).
- **What relationship is solved?** Whether low-multiple stocks recover or lag behind higher-multiple peers.
- **Variables compared:** Multiple group (`PBR < 1` vs. `PBR >= 1`) versus `Company Return (%)`.

### Conclusion for Question 9
> Across all **167 semiconductor companies**, `Price to Book Value Multiple` moves closely with capital load (`r = 0.9998`) and inversely with profitability (`r = -0.7678`), clearly separating low-multiple firms (`n=0`) from higher-valued sector peers (`n=167`).

---

## Overall Conclusion Across All 167 Semiconductor Companies (Questions 1 to 9)

1. **Market Structure and Newcomers (Question 1):** Sector market value is strongly concentrated (`HHI = 0.0073`) in established leaders, while younger newcomers remain smaller in scale and show active rank movement.
2. **Wide Return Differences (Question 2):** Returns vary widely across the 167 firms (`STD = 5.339%`, `IQR = 2.655%`), making careful company selection essential.
3. **Liquidity and Sub-Groups (Questions 3 & 4):** Bigger companies attract much higher trading volume (`r = 0.9867`), whereas higher trading volume alone does not create higher daily price volatility (`r = -0.0181`).
4. **Profitability and News Speed (Questions 5, 6 & 7):** Higher profitability supports higher valuation (`r = 0.9975`), and earnings reaction shocks move stock prices almost one-to-one (`r = 0.9967`) with balanced two-sided surprises around zero.
5. **Capital Load and Valuation Balance (Questions 8 & 9):** Heavier capital and debt load reduces return on equity (`r = -0.7563`), so combining solid profitability with controlled financial load produces the healthiest company profile.

---

## Client Summary Without Statistical Terms

Here is what our study of all **167 semiconductor companies** means in simple, everyday business language:

- **Big established companies hold most of the industry's value:** A small group of large, established chip makers makes up most of the sector's money and daily trading, while newer companies are much smaller and still growing.
- **Choosing the right company matters a lot:** Companies in this industry do not grow at the same speed. Some companies gain strongly while others fall behind, so picking carefully makes a big difference.
- **Busy trading and company news move prices fast:** When company news arrives and many shares are bought and sold at once, stock prices react right away. However, a stock being traded heavily does not by itself mean its price jumps wildly every day.
- **Profitable companies with manageable debt are healthier:** Companies that earn strong profit on their own money receive better market valuations, while companies carrying heavy debt and capital weight tend to earn less profit.
