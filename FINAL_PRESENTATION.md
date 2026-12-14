# FINAL PRESENTATION: QUESTIONS 1 TO 9

Simple overview of the semiconductor analysis across 167 companies, with formulas, chart descriptions, and a summary after each chart.

---

## Question 1: Top-10 Semiconductor Companies and Their Rank Changes

### Direction & Formulas
- Direction: Track Top-10 companies, see how many stayed, newly entered, or dropped out, and how their ranks shifted.
$$\text{Rank Change}_i = \text{StartRank}_i - \text{EndRank}_i, \qquad \text{Share}_i = \frac{\text{MarketCap}_i}{\sum_{j=1}^{167} \text{MarketCap}_j}$$

> **Variables:** Rank Change_i = rank shift (+ up / - down) | StartRank_i = starting rank | EndRank_i = ending rank | Share_i = company market cap share | MarketCap_i = market capitalization


### Chart 1: Top-10 Companies (Stayed vs. New vs. Dropped)
![Question 1 Chart 1](2-natijalar/question_1/q1_bar_1_top10_turnover.svg)
- What it shows: Counts of companies that stayed in Top-10, newly entered Top-10, and dropped out.
### Chart Summary
- Shows how much Top-10 leadership changed over time: some leaders remained, while new firms entered and others dropped out.

### Chart 2: Top-10 Companies Rank Change
![Question 1 Chart 2](2-natijalar/question_1/q1_bar_2_top10_rank_changes.svg)
- What it shows: Upward (`+`) and downward (`-`) rank movement for each Top-10 company.
### Chart Summary
- Shows that companies inside the Top-10 actively move up or down in rank as market values shift.

---

## Question 2: Return Differences Across All 167 Companies

### Direction & Formulas
- Direction: Compare equal-weighted and size-weighted returns and see return spread across size tiers.
$$\bar{R}_{\text{EW}} = \frac{1}{N}\sum_{i=1}^{N} R_i, \qquad \bar{R}_{\text{VW}} = \sum_{i=1}^{N} w_i R_i$$

> **Variables:** R_EW_bar = equal-weighted average return | R_VW_bar = size-weighted average return | R_i = company return | w_i = size weight | N = number of companies (167)


### Chart 1: Return Line Across All 167 Companies
![Question 2 Chart 1](2-natijalar/question_2/q2_chart_1_all_167_returns.svg)
- What it shows: All 167 companies ordered from lowest return to highest return.
### Chart Summary
- Shows a clear gap between lower-return and higher-return companies across the full sector.

### Chart 2: Return Spread Across Large, Medium, and Small Companies
![Question 2 Chart 2](2-natijalar/question_2/q2_chart_2_size_tiers_returns.svg)
- What it shows: Return range and middle level across large, medium, and small company groups.
### Chart Summary
- Shows that return differences appear across all company size tiers, not in just one group.

---

## Question 3: Co-Movement, Size, and Trading Volume

### Direction & Formulas
- Direction: Check how company size relates to trading volume and compare returns across trading groups.
$$\log_{10}(\text{Volume}_i) = \beta_0 + \beta_1 \log_{10}(\text{MarketCap}_i) + \varepsilon_i$$

> **Variables:** log10(Volume_i) = log10 daily trading volume | log10(MarketCap_i) = log10 company size | beta_0 = intercept | beta_1 = slope | epsilon_i = error term


### Chart 1: Company Size vs. Daily Trading Activity
![Question 3 Chart 1](2-natijalar/question_3/q3_chart_1_scatter_size_volume.svg)
- What it shows: Relationship between company size and daily share trading volume.
### Chart Summary
- Larger companies generally have higher daily trading volume and smoother trading activity.

### Chart 2: Returns Across High, Medium, and Low Trading Groups
![Question 3 Chart 2](2-natijalar/question_3/q3_chart_2_liquidity_tiers_returns.svg)
- What it shows: Stock returns grouped by high, medium, and low trading volume.
### Chart Summary
- Active trading happens across companies with varied returns, so high volume alone does not fix the return direction.

---

## Question 4: Sharp Volume Jumps and Volatility

### Direction & Formulas
- Direction: Look at trading volume jumps and check how trading activity relates to price swings.
$$\text{Spike Threshold} = \mu_V + 1.5\sigma_V$$

> **Variables:** Spike Threshold = sharp volume jump cutoff | mu_V = average trading volume | sigma_V = trading volume spread


### Chart 1: Daily Trading Activity vs. Daily Price Swing
![Question 4 Chart 1](2-natijalar/question_4/q4_chart_1_volume_vs_volatility.svg)
- What it shows: Daily trading volume compared against daily price swing size.
### Chart Summary
- Higher trading volume does not automatically mean bigger daily price swings.

### Chart 2: Daily Trading Activity Line Across All 167 Companies
![Question 4 Chart 2](2-natijalar/question_4/q4_chart_2_sorted_volume_167.svg)
- What it shows: Trading volume across all 167 companies against the high-volume jump line.
### Chart Summary
- Most firms sit below the jump line while a smaller group stands out with high trading bursts.

---

## Question 5: Profitability (ROE) and Valuation

### Direction & Formulas
- Direction: See how profitability (`ROE`) relates to market valuation (`PE`).
$$\text{PE}_i = \beta_0 + \beta_1 \text{ROE}_i + \varepsilon_i$$

> **Variables:** PE_i = price-to-earnings multiple | ROE_i = return on equity (profit rate) | beta_0 = intercept | beta_1 = profitability slope | epsilon_i = error term


### Chart 1: Company Profit Rate vs. Market Price Multiple
![Question 5 Chart 1](2-natijalar/question_5/q5_chart_1_roe_vs_pe_scatter.svg)
- What it shows: Relationship between profit rate (`ROE`) and price multiple (`PE`).
### Chart Summary
- Stronger profitability generally aligns with higher valuation multiples.

### Chart 2: Profit Rate Line Across All 167 Companies
![Question 5 Chart 2](2-natijalar/question_5/q5_chart_2_sorted_roe_167.svg)
- What it shows: Profit rate (`ROE`) ordered from lowest to highest across all 167 companies.
### Chart Summary
- Shows a clear difference in profit rate between top-earning and lower-earning companies.

---

## Question 6: News Reaction and 21-Day Return Path

### Direction & Formulas
- Direction: Trace how surprise reaction relates to stock return and how returns move across 21 days (`-10` to `+10`).
$$S_i = R_i \times \log_{10}(\text{Volume}_i), \qquad \text{CAR}_i(-10, +10) = \sum_{t=-10}^{+10} R_{i,t}$$

> **Variables:** S_i = reaction shock force | R_i = stock return | log10(Volume_i) = log10 trading volume | CAR_i(-10, +10) = 21-day cumulative return


### Chart 1: News Surprise Force vs. Stock Return
![Question 6 Chart 1](2-natijalar/question_6/q6_chart_1_shock_vs_return_scatter.svg)
- What it shows: Link between reaction shock and stock return.
### Chart Summary
- Stronger positive or negative reaction shocks match stronger return moves.

### Chart 2: Total Return Path Over 21 Days (Day -10 to Day +10)
![Question 6 Chart 2](2-natijalar/question_6/q6_chart_2_event_window_path.svg)
- What it shows: Cumulative return path across 21 days for positive and negative reaction groups.
### Chart Summary
- Positive and negative reaction groups separate clearly across the 21-day window.

---

## Question 7: Surprise Balance Across All 167 Companies

### Direction & Formulas
- Direction: Check whether surprises lean one way or stay balanced around zero.
$$\bar{S} = \frac{1}{N}\sum_{i=1}^{N} S_i$$

> **Variables:** S_bar = average shock score | S_i = company shock score | N = number of companies (167)


### Chart 1: News Surprise Force Across All 167 Companies
![Question 7 Chart 1](2-natijalar/question_7/q7_chart_1_sorted_shocks_167.svg)
- What it shows: Surprise force across all 167 companies from lowest to highest.
### Chart Summary
- Surprises cover both negative and positive sides and stay balanced near zero overall.

---

## Question 8: Capital Weight, Profit Rate, and Price Swings

### Direction & Formulas
- Direction: Check how capital weight relates to profit rate (`ROE`) and daily price swings.
$$\text{ROE}_i = \alpha_0 + \alpha_1 \log_{10}(L_i) + u_i, \qquad \text{Volatility}_i = \gamma_0 + \gamma_1 \log_{10}(L_i) + v_i$$

> **Variables:** ROE_i = profit rate on equity | Volatility_i = daily price swing size | log10(L_i) = log10 capital / debt weight | alpha_1, gamma_1 = slope coefficients


### Chart 1: Debt & Capital Weight vs. Profit Rate
![Question 8 Chart 1](2-natijalar/question_8/q8_chart_1_debt_vs_roe_scatter.svg)
- What it shows: Capital weight compared against profit rate (`ROE`).
### Chart Summary
- Heavier capital weight tends to line up with lower profit rates.

### Chart 2: Debt & Capital Weight vs. Daily Price Swing
![Question 8 Chart 2](2-natijalar/question_8/q8_chart_2_debt_vs_volatility_scatter.svg)
- What it shows: Capital weight compared against daily price swing size.
### Chart Summary
- Capital weight has a much smaller link to daily price swings than to profit rate.

---

## Question 9: Price-to-Book Ratio (PBR) and Return Groups

### Direction & Formulas
- Direction: Look at how returns compare across low, medium, and high Price-to-Book groups.
$$\text{PBR}_i = \frac{\text{Market Value}_i}{\text{Book Value}_i}$$

> **Variables:** PBR_i = price-to-book ratio | Market Value_i = stock market value | Book Value_i = accounting book value


### Chart 2: Returns Across Low, Medium, and High Price-to-Book Groups
![Question 9 Chart 2](2-natijalar/question_9/q9_chart_2_pbr_tiers_returns.svg)
- What it shows: Return spread across low, medium, and high Price-to-Book company groups.
### Chart Summary
- Wide return spreads appear across all Price-to-Book groups, so valuation ratio should be viewed together with profit and risk.

---

## Client Summary

- Top-10 leaders shift over time as company values and ranks change.
- Return differences are wide across sizes and valuation groups, while trading volume is higher in larger companies.
- Profit rate supports valuation, news shocks move returns and trading together, and capital weight affects profit more than daily price swings.
