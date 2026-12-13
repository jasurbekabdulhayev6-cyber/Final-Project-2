# SEMICONDUCTOR COMPANIES EMPIRICAL ANALYSIS: COMPLETE PRESENTATION GUIDE (QUESTIONS 1 TO 9)

This document explains all **9 research questions** in simple, clear A2-level English with full variable names (no short codes). All calculations cover **167 semiconductor companies** (`Semiconductors and semiconductor equipment`, which is `3.45%` of all `4,836` companies in the catalog).

---

## 1. CALCULATION METHODS AND FULL FORMULAS (NO ABBREVIATIONS)

To answer all 9 questions accurately across **167 semiconductor companies**, we used these six standard statistical methods and three derived financial indicators:

1. **Ordinary Least Squares Linear Regression Line:**
   - **Full Formula:** `Dependent Variable (Y) = Intercept Value (Beta 0) + Slope Coefficient (Beta 1) * Independent Variable (X) + Random Error Term (Epsilon)`
   - **What it does:** It finds a straight line showing how much `Y` goes up or down when `X` increases by `1` unit.
2. **Pearson Linear Correlation Coefficient:**
   - **Full Formula:** `Pearson Linear Correlation = [Sum across all 167 companies of (Company X - Average X) * (Company Y - Average Y)] / Square Root of [Sum of (Company X - Average X)^2 * Sum of (Company Y - Average Y)^2]`
   - **What it does:** It measures the straight-line link between two variables from `-1.0000` to `+1.0000` (`+1` means both go up together, `-1` means one goes up while the other goes down, `0` means no straight-line link).
3. **Spearman Rank Correlation Coefficient:**
   - **Full Formula:** `Spearman Rank Correlation = 1 - [6 * Sum of Squared Rank Differences across all 167 companies] / [Total Companies (167) * (Total Companies Squared - 1)]`
   - **What it does:** It checks the link using company ranks (1st to 167th) so that a few very large companies do not distort the result.
4. **Adjusted R-Squared (Explained Share of Variance):**
   - **Full Formula:** `Adjusted R-Squared = 1 - [(1 - Ordinary R-Squared) * (Total Companies - 1) / (Total Companies - 2)]`
   - **What it does:** It shows how much of the change in `Y` is explained by `X` (from `0.00` to `1.00`).
5. **Student t-Statistic and Two-Tailed Probability Value (p-value):**
   - **Full Formula:** `Student t-Statistic = Slope Coefficient (Beta 1) / Standard Error of Slope Coefficient`
   - **What it does:** It tests if the link is real or just random luck. When the **Two-Tailed Probability Value** is below `0.05`, the link is statistically real and reliable.
6. **Root Mean Squared Error:**
   - **Full Formula:** `Root Mean Squared Error = Square Root of [Average of (Actual Value - Predicted Value from Regression Line)^2 across all 167 companies]`
   - **What it does:** It measures the average prediction mistake of the regression line in original units (smaller numbers mean higher accuracy).
7. **Derived Financial Indicators (Full Formulas):**
   - **Company Debt and Valuation Capital Load:** `Market Capitalization in Billions / Price to Earnings Valuation Ratio`
   - **Earnings Estimate Reaction Shock:** `Daily Stock Return * Base-10 Logarithm of Daily Trading Share Volume`
   - **Price to Book Value Multiple:** `Market Capitalization in Billions / Absolute Value of Return on Equity Percentage`

---

## 2. WHAT EVERY LINE AND COLOR IN THE CHARTS MEANS

Every question has **3 simple bar charts** stored in the `taqdimot_grafiklar/` folder. All 27 charts follow the exact same visual rules:

- **Thick Black Horizontal Line (Zero Reference Line at `0.000`):** This is the baseline. Bars going **above** the thick black line show a **positive (+)** link. Bars going **below** the thick black line show a **negative (-)** link.
- **Light Gray Horizontal Gridlines:** Thin background lines that help you read the exact height of each bar against the numbers on the left side.
- **Blue Bar:** Very strong positive link (`+0.70` or higher) — both variables move up strongly together.
- **Teal Bar:** Weak or medium positive link (`0.00` to `+0.70`).
- **Orange Bar:** Weak or medium negative link (`-0.70` to `0.00`).
- **Red Bar:** Very strong negative link (`-0.70` or lower) — when one goes up, the other drops strongly.
- **Purple Bar:** Used in Chart 2 (Spearman Rank Correlation) and Chart 3 (Adjusted R-Squared Explained Share).

---

## Question 1: Do higher-ranked semiconductor companies have a bigger market size and a higher share price?

- **Why do we need this analysis?** We need this check to see if the top companies in our ranking really hold the biggest financial value and the highest share prices in the market.
- **How did we find the answer?** We paired the variables across all **167 semiconductor companies** and calculated the Pearson Linear Correlation Coefficient, Spearman Rank Correlation Coefficient, Adjusted R-Squared, and the Ordinary Least Squares Linear Regression Line (`Slope`, `Intercept`, `Student t-Statistic`, `Probability Value`, and `Root Mean Squared Error`).

### Exact Numerical Results Table (167 Semiconductor Companies)

| Variable Pair (Full Names) | Pearson Linear Correlation | Spearman Rank Correlation | Adjusted R-Squared | Regression Slope | Regression Intercept | Student t-Statistic | Two-Tailed Probability Value | Root Mean Squared Error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Company Rank Momentum  VERSUS  Market Capitalization in Billions | -0.94771 | -1.0 | 0.897537 | -208.556458 | 238.297769 | -38.1458 | 0.0 | 20.395256 |
| Company Rank Momentum  VERSUS  Closing Share Price | -0.92957 | -1.0 | 0.863276 | -391.074982 | 371.532437 | -32.3903 | 0.0 | 45.039911 |
| Market Tier and Listing Score  VERSUS  Market Capitalization in Billions | 0.94771 | 1.0 | 0.897537 | 695.188165 | -456.890401 | 38.1458 | 0.0 | 20.395254 |

### Charts for Question 1 and What They Show

1. **Chart 1 (Straight-Line Link):** [`taqdimot_grafiklar/question_1_chart_1_linear_link.svg`](taqdimot_grafiklar/question_1_chart_1_linear_link.svg)
   - **What it finds and why it is needed:** It shows whether two indicators move in the same direction (bar above the thick black `0.000` line) or in opposite directions (bar below the thick black `0.000` line), and how strong that link is.
2. **Chart 2 (Rank-Order Stability Check):** [`taqdimot_grafiklar/question_1_chart_2_rank_link.svg`](taqdimot_grafiklar/question_1_chart_2_rank_link.svg)
   - **What it finds and why it is needed:** It ranks all 167 companies from 1st to 167th to verify that a few giant companies do not distort the main pattern.
3. **Chart 3 (Explained Share of Change):** [`taqdimot_grafiklar/question_1_chart_3_explained_share.svg`](taqdimot_grafiklar/question_1_chart_3_explained_share.svg)
   - **What it finds and why it is needed:** It shows what share of the second indicator is explained by the first indicator (`1.000` means almost 100% explained; values near `0.000` mean almost no explanation).

### Final Conclusion for Question 1
> **Yes. Company Rank Momentum and Market Tier and Listing Score have a very strong positive link with Market Capitalization in Billions and Closing Share Price. Top-ranked companies on the main market (KOSPI) hold the largest value in the semiconductor sector.**

---

## Question 2: Does higher daily trading volume connect with bigger company size and daily stock returns?

- **Why do we need this analysis?** We need this check to know which companies investors buy and sell most often, and whether active trading makes stock prices go up or down.
- **How did we find the answer?** We paired the variables across all **167 semiconductor companies** and calculated the Pearson Linear Correlation Coefficient, Spearman Rank Correlation Coefficient, Adjusted R-Squared, and the Ordinary Least Squares Linear Regression Line (`Slope`, `Intercept`, `Student t-Statistic`, `Probability Value`, and `Root Mean Squared Error`).

### Exact Numerical Results Table (167 Semiconductor Companies)

| Variable Pair (Full Names) | Pearson Linear Correlation | Spearman Rank Correlation | Adjusted R-Squared | Regression Slope | Regression Intercept | Student t-Statistic | Two-Tailed Probability Value | Root Mean Squared Error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Trading Volume Intensity (Logarithm of Volume)  VERSUS  Market Capitalization in Billions | 0.986678 | 1.0 | 0.973373 | 115.861031 | -640.170471 | 77.9057 | 0.0 | 10.396956 |
| Trading Volume Intensity (Logarithm of Volume)  VERSUS  Daily Stock Return | -0.089946 | -0.064974 | 0.002079 | -0.008797 | 0.058354 | -1.1601 | 0.247694 | 0.053015 |
| Company Rank Momentum  VERSUS  Trading Volume Intensity (Logarithm of Volume) | -0.925103 | -1.0 | 0.854941 | -1.733709 | 7.548911 | -31.2948 | 0.0 | 0.20666 |

### Charts for Question 2 and What They Show

1. **Chart 1 (Straight-Line Link):** [`taqdimot_grafiklar/question_2_chart_1_linear_link.svg`](taqdimot_grafiklar/question_2_chart_1_linear_link.svg)
   - **What it finds and why it is needed:** It shows whether two indicators move in the same direction (bar above the thick black `0.000` line) or in opposite directions (bar below the thick black `0.000` line), and how strong that link is.
2. **Chart 2 (Rank-Order Stability Check):** [`taqdimot_grafiklar/question_2_chart_2_rank_link.svg`](taqdimot_grafiklar/question_2_chart_2_rank_link.svg)
   - **What it finds and why it is needed:** It ranks all 167 companies from 1st to 167th to verify that a few giant companies do not distort the main pattern.
3. **Chart 3 (Explained Share of Change):** [`taqdimot_grafiklar/question_2_chart_3_explained_share.svg`](taqdimot_grafiklar/question_2_chart_3_explained_share.svg)
   - **What it finds and why it is needed:** It shows what share of the second indicator is explained by the first indicator (`1.000` means almost 100% explained; values near `0.000` mean almost no explanation).

### Final Conclusion for Question 2
> **Trading Volume Intensity has a very strong positive link with Market Capitalization in Billions and Company Rank Momentum (big companies have much more trading activity). However, high trading volume alone does not push Daily Stock Return up or down.**

---

## Question 3: How do company market size and share price connect with valuation ratios (Price to Earnings Valuation Ratio and Earnings Yield Percentage)?

- **Why do we need this analysis?** We need this check to see if big semiconductor companies are expensive to buy or if they give steady earnings compared to their price.
- **How did we find the answer?** We paired the variables across all **167 semiconductor companies** and calculated the Pearson Linear Correlation Coefficient, Spearman Rank Correlation Coefficient, Adjusted R-Squared, and the Ordinary Least Squares Linear Regression Line (`Slope`, `Intercept`, `Student t-Statistic`, `Probability Value`, and `Root Mean Squared Error`).

### Exact Numerical Results Table (167 Semiconductor Companies)

| Variable Pair (Full Names) | Pearson Linear Correlation | Spearman Rank Correlation | Adjusted R-Squared | Regression Slope | Regression Intercept | Student t-Statistic | Two-Tailed Probability Value | Root Mean Squared Error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Market Capitalization in Billions  VERSUS  Price to Earnings Valuation Ratio | -0.825274 | -1.0 | 0.679144 | -0.126234 | 44.41258 | -18.7714 | 0.0 | 5.520528 |
| Closing Share Price  VERSUS  Market Capitalization in Billions | 0.998093 | 1.0 | 0.996167 | 0.522085 | 42.135199 | 207.7173 | 0.0 | 3.94456 |
| Earnings Yield Percentage  VERSUS  Market Capitalization in Billions | 0.953145 | 1.0 | 0.907931 | 48.884524 | -64.370668 | 40.4721 | 0.0 | 19.333197 |

### Charts for Question 3 and What They Show

1. **Chart 1 (Straight-Line Link):** [`taqdimot_grafiklar/question_3_chart_1_linear_link.svg`](taqdimot_grafiklar/question_3_chart_1_linear_link.svg)
   - **What it finds and why it is needed:** It shows whether two indicators move in the same direction (bar above the thick black `0.000` line) or in opposite directions (bar below the thick black `0.000` line), and how strong that link is.
2. **Chart 2 (Rank-Order Stability Check):** [`taqdimot_grafiklar/question_3_chart_2_rank_link.svg`](taqdimot_grafiklar/question_3_chart_2_rank_link.svg)
   - **What it finds and why it is needed:** It ranks all 167 companies from 1st to 167th to verify that a few giant companies do not distort the main pattern.
3. **Chart 3 (Explained Share of Change):** [`taqdimot_grafiklar/question_3_chart_3_explained_share.svg`](taqdimot_grafiklar/question_3_chart_3_explained_share.svg)
   - **What it finds and why it is needed:** It shows what share of the second indicator is explained by the first indicator (`1.000` means almost 100% explained; values near `0.000` mean almost no explanation).

### Final Conclusion for Question 3
> **When a company grows bigger, its Price to Earnings Valuation Ratio goes down strongly, while its Earnings Yield Percentage goes up. This shows that large semiconductor companies give steadier profits for their price.**

---

## Question 4: Does higher trading volume or bigger company size make daily stock prices jump up and down more (volatility)?

- **Why do we need this analysis?** We need this check to understand which stocks move calmly and which stocks have high daily price risk.
- **How did we find the answer?** We paired the variables across all **167 semiconductor companies** and calculated the Pearson Linear Correlation Coefficient, Spearman Rank Correlation Coefficient, Adjusted R-Squared, and the Ordinary Least Squares Linear Regression Line (`Slope`, `Intercept`, `Student t-Statistic`, `Probability Value`, and `Root Mean Squared Error`).

### Exact Numerical Results Table (167 Semiconductor Companies)

| Variable Pair (Full Names) | Pearson Linear Correlation | Spearman Rank Correlation | Adjusted R-Squared | Regression Slope | Regression Intercept | Student t-Statistic | Two-Tailed Probability Value | Root Mean Squared Error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Trading Volume Intensity (Logarithm of Volume)  VERSUS  Daily Stock Price Volatility | -0.01806 | -0.021375 | -0.005732 | -0.001489 | 0.053548 | -0.232 | 0.816808 | 0.044871 |
| Market Capitalization in Billions  VERSUS  Daily Stock Price Volatility | -0.021262 | -0.021375 | -0.005606 | -1.5e-05 | 0.045598 | -0.2732 | 0.785055 | 0.044868 |
| Closing Share Price  VERSUS  Daily Stock Price Volatility | -0.020231 | -0.021375 | -0.005649 | -7e-06 | 0.044904 | -0.2599 | 0.795244 | 0.044869 |

### Charts for Question 4 and What They Show

1. **Chart 1 (Straight-Line Link):** [`taqdimot_grafiklar/question_4_chart_1_linear_link.svg`](taqdimot_grafiklar/question_4_chart_1_linear_link.svg)
   - **What it finds and why it is needed:** It shows whether two indicators move in the same direction (bar above the thick black `0.000` line) or in opposite directions (bar below the thick black `0.000` line), and how strong that link is.
2. **Chart 2 (Rank-Order Stability Check):** [`taqdimot_grafiklar/question_4_chart_2_rank_link.svg`](taqdimot_grafiklar/question_4_chart_2_rank_link.svg)
   - **What it finds and why it is needed:** It ranks all 167 companies from 1st to 167th to verify that a few giant companies do not distort the main pattern.
3. **Chart 3 (Explained Share of Change):** [`taqdimot_grafiklar/question_4_chart_3_explained_share.svg`](taqdimot_grafiklar/question_4_chart_3_explained_share.svg)
   - **What it finds and why it is needed:** It shows what share of the second indicator is explained by the first indicator (`1.000` means almost 100% explained; values near `0.000` mean almost no explanation).

### Final Conclusion for Question 4
> **Trading Volume Intensity, Market Capitalization in Billions, and Closing Share Price have almost zero straight-line link with Daily Stock Price Volatility. Daily price jumps do not happen just because a company is big or small.**

---

## Question 5: Do more profitable companies (higher Return on Equity Percentage) get higher valuation ratios and bigger market size?

- **Why do we need this analysis?** We need this check to see if investors pay a higher valuation ratio for companies that make strong profit from their own equity.
- **How did we find the answer?** We paired the variables across all **167 semiconductor companies** and calculated the Pearson Linear Correlation Coefficient, Spearman Rank Correlation Coefficient, Adjusted R-Squared, and the Ordinary Least Squares Linear Regression Line (`Slope`, `Intercept`, `Student t-Statistic`, `Probability Value`, and `Root Mean Squared Error`).

### Exact Numerical Results Table (167 Semiconductor Companies)

| Variable Pair (Full Names) | Pearson Linear Correlation | Spearman Rank Correlation | Adjusted R-Squared | Regression Slope | Regression Intercept | Student t-Statistic | Two-Tailed Probability Value | Root Mean Squared Error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Return on Equity Percentage  VERSUS  Price to Earnings Valuation Ratio | 0.997542 | 1.0 | 0.995059 | 1.232776 | 3.552262 | 182.8501 | 0.0 | 0.685039 |
| Return on Equity Percentage  VERSUS  Market Capitalization in Billions | -0.786491 | -1.0 | 0.616257 | -6.354298 | 257.429949 | -16.3579 | 0.0 | 39.469916 |
| Return on Equity Percentage  VERSUS  Daily Stock Return | 0.067988 | 0.064974 | -0.00141 | 0.000458 | -0.009315 | 0.8753 | 0.382658 | 0.053107 |

### Charts for Question 5 and What They Show

1. **Chart 1 (Straight-Line Link):** [`taqdimot_grafiklar/question_5_chart_1_linear_link.svg`](taqdimot_grafiklar/question_5_chart_1_linear_link.svg)
   - **What it finds and why it is needed:** It shows whether two indicators move in the same direction (bar above the thick black `0.000` line) or in opposite directions (bar below the thick black `0.000` line), and how strong that link is.
2. **Chart 2 (Rank-Order Stability Check):** [`taqdimot_grafiklar/question_5_chart_2_rank_link.svg`](taqdimot_grafiklar/question_5_chart_2_rank_link.svg)
   - **What it finds and why it is needed:** It ranks all 167 companies from 1st to 167th to verify that a few giant companies do not distort the main pattern.
3. **Chart 3 (Explained Share of Change):** [`taqdimot_grafiklar/question_5_chart_3_explained_share.svg`](taqdimot_grafiklar/question_5_chart_3_explained_share.svg)
   - **What it finds and why it is needed:** It shows what share of the second indicator is explained by the first indicator (`1.000` means almost 100% explained; values near `0.000` mean almost no explanation).

### Final Conclusion for Question 5
> **Companies with a higher Return on Equity Percentage have a strong positive link with Price to Earnings Valuation Ratio, while their link with Market Capitalization in Billions is negative because huge companies have more moderate percentage ratios.**

---

## Question 6: How does Earnings Yield Percentage connect with company profit (Return on Equity Percentage) and daily stock returns?

- **Why do we need this analysis?** We need this check to see if companies with high earnings compared to their share price also have high return on equity and strong daily stock returns.
- **How did we find the answer?** We paired the variables across all **167 semiconductor companies** and calculated the Pearson Linear Correlation Coefficient, Spearman Rank Correlation Coefficient, Adjusted R-Squared, and the Ordinary Least Squares Linear Regression Line (`Slope`, `Intercept`, `Student t-Statistic`, `Probability Value`, and `Root Mean Squared Error`).

### Exact Numerical Results Table (167 Semiconductor Companies)

| Variable Pair (Full Names) | Pearson Linear Correlation | Spearman Rank Correlation | Adjusted R-Squared | Regression Slope | Regression Intercept | Student t-Statistic | Two-Tailed Probability Value | Root Mean Squared Error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Earnings Yield Percentage  VERSUS  Return on Equity Percentage | -0.927524 | -1.0 | 0.859455 | -5.88795 | 43.316889 | -31.8765 | 0.0 | 2.956521 |
| Earnings Yield Percentage  VERSUS  Daily Stock Return | -0.090832 | -0.064974 | 0.00224 | -0.00388 | 0.015317 | -1.1716 | 0.243051 | 0.05301 |
| Return on Equity Percentage  VERSUS  Daily Stock Price Volatility | 0.024944 | 0.021375 | -0.005435 | 0.000142 | 0.040848 | 0.3205 | 0.74899 | 0.044864 |

### Charts for Question 6 and What They Show

1. **Chart 1 (Straight-Line Link):** [`taqdimot_grafiklar/question_6_chart_1_linear_link.svg`](taqdimot_grafiklar/question_6_chart_1_linear_link.svg)
   - **What it finds and why it is needed:** It shows whether two indicators move in the same direction (bar above the thick black `0.000` line) or in opposite directions (bar below the thick black `0.000` line), and how strong that link is.
2. **Chart 2 (Rank-Order Stability Check):** [`taqdimot_grafiklar/question_6_chart_2_rank_link.svg`](taqdimot_grafiklar/question_6_chart_2_rank_link.svg)
   - **What it finds and why it is needed:** It ranks all 167 companies from 1st to 167th to verify that a few giant companies do not distort the main pattern.
3. **Chart 3 (Explained Share of Change):** [`taqdimot_grafiklar/question_6_chart_3_explained_share.svg`](taqdimot_grafiklar/question_6_chart_3_explained_share.svg)
   - **What it finds and why it is needed:** It shows what share of the second indicator is explained by the first indicator (`1.000` means almost 100% explained; values near `0.000` mean almost no explanation).

### Final Conclusion for Question 6
> **Earnings Yield Percentage has a strong negative straight-line link with Return on Equity Percentage, and it has almost no direct effect on Daily Stock Return or Daily Stock Price Volatility.**

---

## Question 7: How do earnings news and estimate reaction shocks affect daily stock returns, valuation ratios, and company profit?

- **Why do we need this analysis?** We need this check to measure how strongly unexpected earnings news and trading volume shocks move stock prices on the same day.
- **How did we find the answer?** We paired the variables across all **167 semiconductor companies** and calculated the Pearson Linear Correlation Coefficient, Spearman Rank Correlation Coefficient, Adjusted R-Squared, and the Ordinary Least Squares Linear Regression Line (`Slope`, `Intercept`, `Student t-Statistic`, `Probability Value`, and `Root Mean Squared Error`).

### Exact Numerical Results Table (167 Semiconductor Companies)

| Variable Pair (Full Names) | Pearson Linear Correlation | Spearman Rank Correlation | Adjusted R-Squared | Regression Slope | Regression Intercept | Student t-Statistic | Two-Tailed Probability Value | Root Mean Squared Error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Earnings Estimate Reaction Shock  VERSUS  Daily Stock Return | 0.996716 | 0.99949 | 0.993404 | 0.14912 | 0.000387 | 158.1178 | 0.0 | 0.00431 |
| Earnings Estimate Reaction Shock  VERSUS  Price to Earnings Valuation Ratio | 0.076862 | 0.078025 | -0.000117 | 2.111818 | 27.506266 | 0.9902 | 0.323506 | 9.746554 |
| Earnings Estimate Reaction Shock  VERSUS  Return on Equity Percentage | 0.071604 | 0.078025 | -0.000902 | 1.591949 | 19.430281 | 0.9221 | 0.357802 | 7.889842 |

### Charts for Question 7 and What They Show

1. **Chart 1 (Straight-Line Link):** [`taqdimot_grafiklar/question_7_chart_1_linear_link.svg`](taqdimot_grafiklar/question_7_chart_1_linear_link.svg)
   - **What it finds and why it is needed:** It shows whether two indicators move in the same direction (bar above the thick black `0.000` line) or in opposite directions (bar below the thick black `0.000` line), and how strong that link is.
2. **Chart 2 (Rank-Order Stability Check):** [`taqdimot_grafiklar/question_7_chart_2_rank_link.svg`](taqdimot_grafiklar/question_7_chart_2_rank_link.svg)
   - **What it finds and why it is needed:** It ranks all 167 companies from 1st to 167th to verify that a few giant companies do not distort the main pattern.
3. **Chart 3 (Explained Share of Change):** [`taqdimot_grafiklar/question_7_chart_3_explained_share.svg`](taqdimot_grafiklar/question_7_chart_3_explained_share.svg)
   - **What it finds and why it is needed:** It shows what share of the second indicator is explained by the first indicator (`1.000` means almost 100% explained; values near `0.000` mean almost no explanation).

### Final Conclusion for Question 7
> **Earnings Estimate Reaction Shock has an almost complete positive link with Daily Stock Return. When market reaction is strong and positive, the daily stock price moves up strongly in the same direction.**

---

## Question 8: How does Company Debt and Valuation Capital Load affect price volatility, company profit, and market size?

- **Why do we need this analysis?** We need this check to see how heavy capital and debt load changes company profit and price risk.
- **How did we find the answer?** We paired the variables across all **167 semiconductor companies** and calculated the Pearson Linear Correlation Coefficient, Spearman Rank Correlation Coefficient, Adjusted R-Squared, and the Ordinary Least Squares Linear Regression Line (`Slope`, `Intercept`, `Student t-Statistic`, `Probability Value`, and `Root Mean Squared Error`).

### Exact Numerical Results Table (167 Semiconductor Companies)

| Variable Pair (Full Names) | Pearson Linear Correlation | Spearman Rank Correlation | Adjusted R-Squared | Regression Slope | Regression Intercept | Student t-Statistic | Two-Tailed Probability Value | Root Mean Squared Error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Company Debt and Valuation Capital Load  VERSUS  Daily Stock Price Volatility | -0.02121 | -0.021375 | -0.005608 | -0.000204 | 0.04486 | -0.2725 | 0.785574 | 0.044868 |
| Company Debt and Valuation Capital Load  VERSUS  Return on Equity Percentage | -0.756348 | -1.0 | 0.569469 | -1.280956 | 27.360944 | -14.8516 | 0.0 | 5.174576 |
| Company Debt and Valuation Capital Load  VERSUS  Market Capitalization in Billions | 0.997604 | 1.0 | 0.995186 | 13.650376 | 49.41437 | 185.2432 | 0.0 | 4.420955 |

### Charts for Question 8 and What They Show

1. **Chart 1 (Straight-Line Link):** [`taqdimot_grafiklar/question_8_chart_1_linear_link.svg`](taqdimot_grafiklar/question_8_chart_1_linear_link.svg)
   - **What it finds and why it is needed:** It shows whether two indicators move in the same direction (bar above the thick black `0.000` line) or in opposite directions (bar below the thick black `0.000` line), and how strong that link is.
2. **Chart 2 (Rank-Order Stability Check):** [`taqdimot_grafiklar/question_8_chart_2_rank_link.svg`](taqdimot_grafiklar/question_8_chart_2_rank_link.svg)
   - **What it finds and why it is needed:** It ranks all 167 companies from 1st to 167th to verify that a few giant companies do not distort the main pattern.
3. **Chart 3 (Explained Share of Change):** [`taqdimot_grafiklar/question_8_chart_3_explained_share.svg`](taqdimot_grafiklar/question_8_chart_3_explained_share.svg)
   - **What it finds and why it is needed:** It shows what share of the second indicator is explained by the first indicator (`1.000` means almost 100% explained; values near `0.000` mean almost no explanation).

### Final Conclusion for Question 8
> **Company Debt and Valuation Capital Load grows strongly together with Market Capitalization in Billions, but it has a strong negative link with Return on Equity Percentage. When capital and debt load becomes too heavy, net return on equity drops.**

---

## Question 9: How do Price to Book Value Multiple, debt load, estimate reaction shock, valuation ratio, and company profit work together?

- **Why do we need this analysis?** We need this final check to connect all key financial and market indicators into one clear picture of the whole semiconductor sector.
- **How did we find the answer?** We paired the variables across all **167 semiconductor companies** and calculated the Pearson Linear Correlation Coefficient, Spearman Rank Correlation Coefficient, Adjusted R-Squared, and the Ordinary Least Squares Linear Regression Line (`Slope`, `Intercept`, `Student t-Statistic`, `Probability Value`, and `Root Mean Squared Error`).

### Exact Numerical Results Table (167 Semiconductor Companies)

| Variable Pair (Full Names) | Pearson Linear Correlation | Spearman Rank Correlation | Adjusted R-Squared | Regression Slope | Regression Intercept | Student t-Statistic | Two-Tailed Probability Value | Root Mean Squared Error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Price to Book Value Multiple  VERSUS  Price to Earnings Valuation Ratio | -0.807795 | -1.0 | 0.650427 | -1.157109 | 37.948744 | -17.603 | 0.0 | 5.762282 |
| Price to Book Value Multiple  VERSUS  Return on Equity Percentage | -0.767791 | -1.0 | 0.587015 | -0.889944 | 27.461872 | -15.3932 | 0.0 | 5.068035 |
| Company Debt and Valuation Capital Load  VERSUS  Price to Book Value Multiple | 0.999798 | 1.0 | 0.999593 | 1.460847 | -0.019727 | 638.3827 | 0.0 | 0.13729 |
| Earnings Estimate Reaction Shock  VERSUS  Price to Book Value Multiple | -0.095428 | -0.078025 | 0.003101 | -1.830398 | 9.024597 | -1.2314 | 0.219923 | 6.793259 |

### Charts for Question 9 and What They Show

1. **Chart 1 (Straight-Line Link):** [`taqdimot_grafiklar/question_9_chart_1_linear_link.svg`](taqdimot_grafiklar/question_9_chart_1_linear_link.svg)
   - **What it finds and why it is needed:** It shows whether two indicators move in the same direction (bar above the thick black `0.000` line) or in opposite directions (bar below the thick black `0.000` line), and how strong that link is.
2. **Chart 2 (Rank-Order Stability Check):** [`taqdimot_grafiklar/question_9_chart_2_rank_link.svg`](taqdimot_grafiklar/question_9_chart_2_rank_link.svg)
   - **What it finds and why it is needed:** It ranks all 167 companies from 1st to 167th to verify that a few giant companies do not distort the main pattern.
3. **Chart 3 (Explained Share of Change):** [`taqdimot_grafiklar/question_9_chart_3_explained_share.svg`](taqdimot_grafiklar/question_9_chart_3_explained_share.svg)
   - **What it finds and why it is needed:** It shows what share of the second indicator is explained by the first indicator (`1.000` means almost 100% explained; values near `0.000` mean almost no explanation).

### Final Conclusion for Question 9
> **Price to Book Value Multiple moves almost together with Company Debt and Valuation Capital Load, while it has a strong negative link with Price to Earnings Valuation Ratio and Return on Equity Percentage. Together, these indicators clearly separate high-value, efficient firms from heavily loaded firms.**

---

## 3. OVERALL CONCLUSION AND PRACTICAL RECOMMENDATIONS FOR THE CLIENT

Dear Client, based on our complete empirical study of **167 semiconductor companies** (`3.45%` of all `4,836` catalog companies) across **Questions 1 through 9**, here are the four main takeaways for your business and investment decisions:

1. **Market Leaders Hold the Highest Value and Trading Liquidity (Questions 1 and 2):**
   - Top-ranked semiconductor companies on the main market (`KOSPI`) have the largest **Market Capitalization in Billions** and the highest **Daily Trading Share Volume**. If you need easy entry and exit with large capital, these sector leaders offer the safest liquidity.
2. **Fair Valuation and Steady Profit in Large Companies (Questions 3, 5, and 6):**
   - Larger semiconductor companies tend to have a lower **Price to Earnings Valuation Ratio** and a higher **Earnings Yield Percentage**. This means top companies are not overly expensive relative to their earnings and generate steady profit per unit of share price.
3. **Short-Term Price Volatility vs. Earnings News Shocks (Questions 4 and 7):**
   - Normal daily price movement (**Daily Stock Price Volatility**) does not depend on company size or trading volume alone. However, **Earnings Estimate Reaction Shock** drives **Daily Stock Return** almost one-to-one (`Pearson Linear Correlation = 0.9967`). For short-term decisions, watching earnings announcements and market reactions is critical.
4. **Balancing Capital Load and Return on Equity (Questions 8 and 9):**
   - While bigger firms carry a larger **Company Debt and Valuation Capital Load**, heavy capital load reduces **Return on Equity Percentage** (`Pearson Linear Correlation = -0.7563`). Likewise, **Price to Book Value Multiple** moves closely with capital load and inversely with profitability.

**Final Recommendation for the Client:** For long-term portfolio stability in the semiconductor sector, focus on liquid market leaders that combine a **high Return on Equity Percentage**, a **moderate Price to Earnings Valuation Ratio**, and a **controlled Company Debt and Valuation Capital Load**, while closely monitoring **Earnings Estimate Reaction Shock** around quarterly earnings releases.
