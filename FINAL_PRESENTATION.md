# FINAL PRESENTATION: QUESTIONS 1 TO 9

Clear, plain-language guide to our 167 semiconductor companies across Questions 1 to 9, keeping the existing calculation formulas and adding simple explanations, chart variable names, and broad summaries under every chart.

---

### Red Dashed Line = Average Direction Line (OLS Linear Regression Line)
- **Meaning:** It is the OLS best-fit regression line ($\hat{Y} = \beta_0 + \beta_1 X$) drawn across the scatter plots that minimizes the squared vertical distances ($\min \sum_{i=1}^{n} (Y_i - \hat{Y}_i)^2$) from all data points to show the overall average trend.

$$\hat{Y} = \beta_0 + \beta_1 X, \qquad \beta_1 = \frac{\sum_{i=1}^{n} (X_i - \bar{X})(Y_i - \bar{Y})}{\sum_{i=1}^{n} (X_i - \bar{X})^2}, \qquad \beta_0 = \bar{Y} - \beta_1 \bar{X}$$

> **Variables:** Y_hat = predicted average value on the vertical axis | X = indicator on the horizontal axis | beta_1 = slope (upward or downward trend direction) | beta_0 = intercept | X_bar, Y_bar = sample means of X and Y | n = number of companies (167)

---
## Question 1: Top-10 Semiconductor Companies and Their Rank Changes

### Simple Explanation & Direction
- **Market Cap:** Total value of a company's shares on the stock market; bigger market cap means larger size.
- **Start Rank vs. End Rank:** Where a company stands from `#1` (biggest) down to `#167` (smallest) at the start and end.
- **Rank Change:** Positive (`+`) means moving up toward `#1`, negative (`-`) means moving down, and `0` means staying put.
- **Direction:** Track Top-10 companies, see how many stayed, newly entered, or dropped out, and see how their ranks shifted.

$$\text{Rank Change}_i = \text{StartRank}_i - \text{EndRank}_i, \qquad \text{Share}_i = \frac{\text{MarketCap}_i}{\sum_{j=1}^{167} \text{MarketCap}_j}$$

> **Variables:** Rank Change_i = rank shift (+ up / - down) | StartRank_i = starting rank | EndRank_i = ending rank | Share_i = company market cap share | MarketCap_i = market capitalization

### Chart 1: Top-10 Companies (Stayed vs. New vs. Dropped)
![Question 1 Chart 1](2-natijalar/question_1/q1_bar_1_top10_turnover.svg)
- **What we are studying:** How many Top-10 spots stayed with the same companies, how many new companies entered Top-10, and how many dropped out.
- **Chart Variables:** Horizontal axis = `Stayed in Top-10`, `Newly Entered Top-10`, `Dropped Out of Top-10` (membership status); Vertical axis = `Number of Companies` (count out of 10).
- **How the chart looks:** Three vertical bars side by side (blue for stayed, green for newly entered, red for dropped out) with counts shown above each bar.
### Chart Summary
- Shows how much Top-10 leadership rotated over time: some top firms kept their place, while new companies broke into the Top-10 and others dropped below it.

### Chart 2: Top-10 Companies Rank Change
![Question 1 Chart 2](2-natijalar/question_1/q1_bar_2_top10_rank_changes.svg)
- **What we are studying:** How many rank spots each Top-10 company moved up or down.
- **Chart Variables:** Vertical axis = `Top-10 Company Name, Start Rank & End Rank`; Horizontal axis = `Rank Change` (number of spots moved up `+` or down `-`).
- **How the chart looks:** A center zero line with green bars extending right for upward movers, red bars extending left for downward movers, and blue dots for unchanged rank.
### Chart Summary
- Shows that companies inside the Top-10 actively shift up or down in rank as market values change.

---

## Question 2: Return Differences Across All 167 Companies

### Simple Explanation & Direction
- **Stock Return:** Percentage gain (`+`) or loss (`-`) on a stock.
- **Equal-Weighted vs. Size-Weighted Average:** Equal-weighted gives every company an equal share; size-weighted gives bigger companies more weight.
- **Direction:** Compare equal-weighted and size-weighted returns and see return spread across size tiers.

$$\bar{R}_{\text{EW}} = \frac{1}{N}\sum_{i=1}^{N} R_i, \qquad \bar{R}_{\text{VW}} = \sum_{i=1}^{N} w_i R_i$$

> **Variables:** R_EW_bar = equal-weighted average return | R_VW_bar = size-weighted average return | R_i = company return | w_i = size weight | N = number of companies (167)

### Chart 1: Return Line Across All 167 Companies
![Question 2 Chart 1](2-natijalar/question_2/q2_chart_1_all_167_returns.svg)
- **What we are studying:** How returns line up across all 167 companies from lowest to highest.
- **Chart Variables:** Horizontal axis = `Companies #1 to #167` (ordered from lowest to highest return); Vertical axis = `Company Return (%)`.
- **How the chart looks:** A smooth curve rising from left to right across all 167 companies alongside reference average lines.
### Chart Summary
- Shows a clear gap between lower-return and higher-return chip companies across the full 167-company sector.

### Chart 2: Return Spread Across Large, Medium, and Small Companies
![Question 2 Chart 2](2-natijalar/question_2/q2_chart_2_size_tiers_returns.svg)
- **What we are studying:** Whether return differences are wide or narrow in large, medium, and small companies.
- **Chart Variables:** Horizontal axis = `Size Tiers` (`Large Companies`, `Medium Companies`, `Small Companies`); Vertical axis = `Company Return (%)`.
- **How the chart looks:** Three side-by-side range boxes showing the middle return line, middle spread box, and outer spread across each size group.
### Chart Summary
- Shows that return differences appear across all company size tiers rather than belonging to just one size group.

---

## Question 3: Co-Movement, Size, and Trading Volume

### Simple Explanation & Direction
- **Trading Volume & Log10 Scale:** Daily shares traded, shown on a `Log10` scale so big and small numbers fit clearly.
- **Direction:** Check how company size relates to trading volume and compare returns across trading groups.

$$\log_{10}(\text{Volume}_i) = \beta_0 + \beta_1 \log_{10}(\text{MarketCap}_i) + \varepsilon_i$$

> **Variables:** log10(Volume_i) = log10 daily trading volume | log10(MarketCap_i) = log10 company size | beta_0 = intercept | beta_1 = slope | epsilon_i = error term

### Chart 1: Company Size vs. Daily Trading Activity
![Question 3 Chart 1](2-natijalar/question_3/q3_chart_1_scatter_size_volume.svg)
- **What we are studying:** Whether bigger companies also have higher daily trading volume.
- **Chart Variables:** Horizontal axis = `Log10 Market Cap` (company size); Vertical axis = `Log10 Daily Trading Volume` (daily shares traded).
- **How the chart looks:** Dots rising generally from bottom-left to top-right along a dashed trend line.
### Chart Summary
- Larger companies generally have higher daily trading volume and smoother trading activity.

### Chart 2: Returns Across High, Medium, and Low Trading Groups
![Question 3 Chart 2](2-natijalar/question_3/q3_chart_2_liquidity_tiers_returns.svg)
- **What we are studying:** How returns compare across high, medium, and low trading volume groups.
- **Chart Variables:** Horizontal axis = `Trading Volume Tiers` (`High`, `Medium`, `Low`); Vertical axis = `Company Return (%)`.
- **How the chart looks:** Three vertical range boxes placed side by side showing middle levels and return spread in each group.
### Chart Summary
- Active trading happens across companies with varied returns, so busy trading alone does not fix the return direction.

---

## Question 4: Sharp Volume Jumps and Volatility

### Simple Explanation & Direction
- **Sharp Volume Jump & Price Swing:** A sudden jump in trading volume compared with daily price swing size (volatility).
- **Direction:** Look at trading volume jumps and check how trading activity relates to price swings.

$$\text{Spike Threshold} = \mu_V + 1.5\sigma_V$$

> **Variables:** Spike Threshold = sharp volume jump cutoff | mu_V = average trading volume | sigma_V = trading volume spread

### Chart 1: Daily Trading Activity vs. Daily Price Swing
![Question 4 Chart 1](2-natijalar/question_4/q4_chart_1_volume_vs_volatility.svg)
- **What we are studying:** Whether higher daily trading volume brings bigger daily price swings.
- **Chart Variables:** Horizontal axis = `Log10 Daily Trading Volume`; Vertical axis = `Daily Price Volatility (%)` (daily price swing size).
- **How the chart looks:** Dots spread across the plot with a relatively flat dashed trend line.
### Chart Summary
- Higher trading volume does not automatically mean bigger daily price swings.

### Chart 2: Daily Trading Activity Line Across All 167 Companies
![Question 4 Chart 2](2-natijalar/question_4/q4_chart_2_sorted_volume_167.svg)
- **What we are studying:** How trading volume rises across all 167 companies relative to the sharp jump line.
- **Chart Variables:** Horizontal axis = `Companies #1 to #167` (ordered from lowest to highest trading volume); Vertical axis = `Log10 Daily Trading Volume` (with jump threshold line).
- **How the chart looks:** A rising curve across all 167 firms that crosses a horizontal jump threshold line near the top end.
### Chart Summary
- Most firms sit below the jump line while a smaller group stands out with high trading bursts.

---

## Question 5: Profitability (ROE) and Valuation

### Simple Explanation & Direction
- **ROE & PE Ratio:** `ROE` is profit rate on equity; `PE` is how much investors pay relative to earnings.
- **Direction:** See how profitability (`ROE`) relates to market valuation (`PE`).

$$\text{PE}_i = \beta_0 + \beta_1 \text{ROE}_i + \varepsilon_i$$

> **Variables:** PE_i = price-to-earnings multiple | ROE_i = return on equity (profit rate) | beta_0 = intercept | beta_1 = profitability slope | epsilon_i = error term

### Chart 1: Company Profit Rate vs. Market Price Multiple
![Question 5 Chart 1](2-natijalar/question_5/q5_chart_1_roe_vs_pe_scatter.svg)
- **What we are studying:** Whether stronger profit rates (`ROE`) go together with higher price multiples (`PE`).
- **Chart Variables:** Horizontal axis = `ROE (%)` (profit rate on equity); Vertical axis = `PE Ratio` (valuation multiple).
- **How the chart looks:** Dots sloping upward from left to right along a rising dashed trend line.
### Chart Summary
- Stronger profitability generally aligns with higher valuation multiples.

### Chart 2: Profit Rate Line Across All 167 Companies
![Question 5 Chart 2](2-natijalar/question_5/q5_chart_2_sorted_roe_167.svg)
- **What we are studying:** How profit rates (`ROE`) compare across all 167 companies from lowest to highest.
- **Chart Variables:** Horizontal axis = `Companies #1 to #167` (ordered from lowest to highest ROE); Vertical axis = `ROE (%)`.
- **How the chart looks:** A continuous curve rising from left to right across all 167 companies.
### Chart Summary
- Shows a clear difference in profit rate between top-earning and lower-earning companies.

---

## Question 6: News Reaction and 21-Day Return Path

### Simple Explanation & Direction
- **Reaction Shock & 21-Day Path:** Combined strength of return and trading volume (`Shock`), and total return over 21 days (`-10` to `+10`).
- **Direction:** Trace how surprise reaction relates to stock return and how returns move across 21 days (`-10` to `+10`).

$$S_i = R_i \times \log_{10}(\text{Volume}_i), \qquad \text{CAR}_i(-10, +10) = \sum_{t=-10}^{+10} R_{i,t}$$

> **Variables:** S_i = reaction shock force | R_i = stock return | log10(Volume_i) = log10 trading volume | CAR_i(-10, +10) = 21-day cumulative return

### Chart 1: News Surprise Force vs. Stock Return
![Question 6 Chart 1](2-natijalar/question_6/q6_chart_1_shock_vs_return_scatter.svg)
- **What we are studying:** How closely reaction shock aligns with stock return.
- **Chart Variables:** Horizontal axis = `Reaction Shock Score` ($S_i$); Vertical axis = `Stock Return (%)` ($R_i$).
- **How the chart looks:** Points forming an upward diagonal pattern along the dashed trend line.
### Chart Summary
- Stronger positive or negative reaction shocks match stronger return moves.

### Chart 2: Total Return Path Over 21 Days (Day -10 to Day +10)
![Question 6 Chart 2](2-natijalar/question_6/q6_chart_2_event_window_path.svg)
- **What we are studying:** How total accumulated return moves from `Day -10` to `Day +10` for positive vs. negative reaction groups.
- **Chart Variables:** Horizontal axis = `Event Window Days (-10 to +10)`; Vertical axis = `Cumulative Return (%)`.
- **How the chart looks:** Two lines starting near zero and separating—one trending upward and one trending downward.
### Chart Summary
- Positive and negative reaction groups separate clearly across the 21-day window.

---

## Question 7: Surprise Balance Across All 167 Companies

### Simple Explanation & Direction
- **Surprise Balance:** Whether surprise scores lean mostly positive, mostly negative, or stay balanced around zero.
- **Direction:** Check whether surprises lean one way or stay balanced around zero.

$$\bar{S} = \frac{1}{N}\sum_{i=1}^{N} S_i$$

> **Variables:** S_bar = average shock score | S_i = company shock score | N = number of companies (167)

### Chart 1: News Surprise Force Across All 167 Companies
![Question 7 Chart 1](2-natijalar/question_7/q7_chart_1_sorted_shocks_167.svg)
- **What we are studying:** Surprise scores across all 167 companies from lowest to highest.
- **Chart Variables:** Horizontal axis = `Companies #1 to #167` (ordered from lowest to highest surprise score); Vertical axis = `Reaction Shock Score` ($S_i$).
- **How the chart looks:** A curve rising from negative values on the left, crossing zero, and reaching positive values on the right.
### Chart Summary
- Surprises cover both negative and positive sides and stay balanced near zero overall.

---

## Question 8: Capital Weight, Profit Rate, and Price Swings

### Simple Explanation & Direction
- **Capital Weight:** Financial and valuation load (`L_i`) compared with profit rate (`ROE`) and daily price swings.
- **Direction:** Check how capital weight relates to profit rate (`ROE`) and daily price swings.

$$\text{ROE}_i = \alpha_0 + \alpha_1 \log_{10}(L_i) + u_i, \qquad \text{Volatility}_i = \gamma_0 + \gamma_1 \log_{10}(L_i) + v_i$$

> **Variables:** ROE_i = profit rate on equity | Volatility_i = daily price swing size | log10(L_i) = log10 capital / debt weight | alpha_1, gamma_1 = slope coefficients

### Chart 1: Debt & Capital Weight vs. Profit Rate
![Question 8 Chart 1](2-natijalar/question_8/q8_chart_1_debt_vs_roe_scatter.svg)
- **What we are studying:** How capital weight relates to profit rate (`ROE`).
- **Chart Variables:** Horizontal axis = `Log10 Capital Load` ($\log_{10}(L_i)$); Vertical axis = `ROE (%)` (profit rate on equity).
- **How the chart looks:** Dots sloping downward from left to right along a falling dashed line.
### Chart Summary
- Heavier capital weight tends to line up with lower profit rates.

### Chart 2: Debt & Capital Weight vs. Daily Price Swing
![Question 8 Chart 2](2-natijalar/question_8/q8_chart_2_debt_vs_volatility_scatter.svg)
- **What we are studying:** How capital weight relates to daily price swing size.
- **Chart Variables:** Horizontal axis = `Log10 Capital Load` ($\log_{10}(L_i)$); Vertical axis = `Daily Price Volatility (%)`.
- **How the chart looks:** Scattered dots with a nearly flat dashed trend line.
### Chart Summary
- Capital weight has a much smaller link to daily price swings than to profit rate.

---

## Question 9: Price-to-Book Ratio (PBR) and Return Groups

### Simple Explanation & Direction
- **Price-to-Book Ratio (PBR):** Market value compared with book value across low, medium, and high PBR groups.
- **Direction:** Look at how returns compare across low, medium, and high Price-to-Book groups.

$$\text{PBR}_i = \frac{\text{Market Value}_i}{\text{Book Value}_i}$$

> **Variables:** PBR_i = price-to-book ratio | Market Value_i = stock market value | Book Value_i = accounting book value

### Chart 2: Returns Across Low, Medium, and High Price-to-Book Groups
![Question 9 Chart 2](2-natijalar/question_9/q9_chart_2_pbr_tiers_returns.svg)
- **What we are studying:** How returns compare across low, medium, and high Price-to-Book groups.
- **Chart Variables:** Horizontal axis = `PBR Groups` (`Low`, `Medium`, `High`); Vertical axis = `Company Return (%)`.
- **How the chart looks:** Three side-by-side range boxes showing middle return and spread in each PBR group.
### Chart Summary
- Wide return spreads appear across all Price-to-Book groups, so valuation ratio should be viewed together with profit and risk.

---

## Client Summary

- Top-10 leaders shift over time as company values and ranks change.
- Return differences are wide across sizes and valuation groups, while trading volume is higher in larger companies.
- Profit rate supports valuation, news shocks move returns and trading together, and capital weight affects profit more than daily price swings.
