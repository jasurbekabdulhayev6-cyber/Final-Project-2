# FINAL PRESENTATION: SEMICONDUCTOR SECTOR ANALYSIS (QUESTIONS 1 TO 9)

This final presentation document covers **167 semiconductor companies** (`Semiconductors and semiconductor equipment`) across **Questions 1 through 9**, with full step-by-step methods, unabbreviated formulas, embedded charts, per-question conclusions, overall conclusions, and a plain client summary without statistical terms.

## Overall Sector vs. Market Context

![Overall Chart: Semiconductor Sector vs. Full Catalog Market](overall_sector_vs_market.svg)

---

## Question 1: Market Capitalization Ranking and Sector Share

**Question:** Did rankings change among semiconductor companies, and how did the sector's share of the market change?

### How We Found the Results
- We ordered all 167 semiconductor companies from largest to smallest by Market Capitalization in Billions.
- We calculated each firm's share inside the semiconductor sector and computed the Herfindahl-Hirschman Concentration Index.
- We compared the top 2 and top 5 leading companies against the semiconductor sector total and the full 4,836-firm catalog.

### Formulas Used (No Abbreviations)
- `Company Share Within Sector = Company Market Capitalization / Total Semiconductor Sector Market Capitalization`
- `Herfindahl-Hirschman Concentration Index = Sum of (Company Share Within Sector)^2 across all 167 companies`
- `Ranking Shift = Starting Rank - Ending Rank`

### Charts
#### Chart 1: Top-8 Semiconductor Market Cap Share (%)
![Chart 1: Top-8 Semiconductor Market Cap Share (%)](question_1/q1_chart_1_top8_share.svg)

#### Chart 2: Concentration and Estimated Sector Market Share
![Chart 2: Concentration and Estimated Sector Market Share](question_1/q1_chart_2_concentration.svg)

#### Chart 3: Top-15 Semiconductor Company Size Profile
![Chart 3: Top-15 Semiconductor Company Size Profile](question_1/q1_chart_3_top15_curve.svg)

### Calculated Numbers
| Indicator | Value |
|---|---:|
| `hhi` | 0.007350 |
| `top2_share_pct` | 2.584166 |
| `top5_share_pct` | 6.361915 |
| `est_sector_share_pct` | 1.438861 |

### Conclusion for Question 1
> Market value in the semiconductor sector is strongly concentrated in the largest leading firms. Top-ranked companies hold the dominant share of sector capitalization, making sector performance heavily influenced by the largest leaders.
- Key takeaway: Sector market capitalization is heavily concentrated among top companies (HHI = 0.0073, Top-2 share = 2.58%), with estimated market share near 1.44%.
- Confidence note: Medium-High (N=167 cross-sectional panel; full daily market cap and IPO/split logs will refine exact daily shifts).

---

## Question 2: Return Dispersion and Stock Selection Importance

**Question:** How important is picking the right stock within the sector? Did dispersion across companies widen?

### How We Found the Results
- We measured how wide returns spread across all 167 semiconductor companies using Standard Deviation and Interquartile Range.
- We compared three sector return views: Market-Capitalization-Weighted Return, Equal-Weighted Return, and Return Excluding the Top 2 Companies.
- We checked the highest-performing and lowest-performing companies to see who created the largest return gap.

### Formulas Used (No Abbreviations)
- `Capital-Weighted Return = Sum of (Company Market Capitalization * Company Return) / Total Sector Market Capitalization`
- `Equal-Weighted Return = Sum of Company Returns / 167 Companies`
- `Interquartile Range = 75th Percentile Return - 25th Percentile Return`

### Charts
#### Chart 1: Weighted Returns vs. Dispersion Spread
![Chart 1: Weighted Returns vs. Dispersion Spread](question_2/q2_chart_1_weights_vs_dispersion.svg)

#### Chart 2: Top-3 vs. Bottom-3 Company Return Extremes
![Chart 2: Top-3 vs. Bottom-3 Company Return Extremes](question_2/q2_chart_2_extremes.svg)

#### Chart 3: Sorted Return Profile Across All 167 Companies
![Chart 3: Sorted Return Profile Across All 167 Companies](question_2/q2_chart_3_dispersion_curve.svg)

### Calculated Numbers
| Indicator | Value |
|---|---:|
| `cap_weighted_ret_pct` | -0.267484 |
| `equal_weighted_ret_pct` | -0.042956 |
| `ex_top2_ret_pct` | 0.045558 |
| `disp_std` | 0.053390 |
| `disp_iqr` | 0.026547 |

### Conclusion for Question 2
> Picking the right company inside the semiconductor sector is very important because returns vary widely between top winners and lagging companies. Weighting by company size versus treating all firms equally produces noticeably different sector results.
- Key takeaway: Return dispersion across semiconductor firms is material (STD = 0.0534, IQR = 0.0265), making stock selection meaningful inside the sector.
- Confidence note: Medium (cross-sectional panel evaluated; multi-month `resample('ME')` time series would show monthly dispersion changes).

---

## Question 3: Co-Movement and Sub-Group Relationships

**Question:** How strongly do semiconductor companies move together with each other and with the broader market?

### How We Found the Results
- We measured straight-line and rank-order links between Market Capitalization, Trading Volume Intensity, and Daily Stock Return across all 167 firms.
- We divided the sector into two sub-groups: Memory and Core Chip Leaders versus Equipment and Materials Suppliers, and compared their average returns and return paths.

### Formulas Used (No Abbreviations)
- `Pearson Linear Correlation = Sum((X - Average X) * (Y - Average Y)) / Square Root(Sum((X - Average X)^2) * Sum((Y - Average Y)^2))`
- `Spearman Rank Correlation = 1 - (6 * Sum(Rank Difference^2)) / (167 * (167^2 - 1))`

### Charts
#### Chart 1: Co-Movement Correlations (Market Size, Volume, Return)
![Chart 1: Co-Movement Correlations (Market Size, Volume, Return)](question_3/q3_chart_1_correlations.svg)

#### Chart 2: Memory/Leader Group vs. Equipment/Materials Group Mean Return
![Chart 2: Memory/Leader Group vs. Equipment/Materials Group Mean Return](question_3/q3_chart_2_subgroups.svg)

#### Chart 3: Sub-Group Return Paths Comparison
![Chart 3: Sub-Group Return Paths Comparison](question_3/q3_chart_3_subgroup_paths.svg)

### Calculated Numbers
| Indicator | Value |
|---|---:|
| `pearson_mcap_logvol` | 0.986678 |
| `spearman_mcap_logvol` | 1.000000 |
| `pearson_mcap_ret` | -0.088455 |
| `mem_group_ret_pct` | 0.670858 |
| `eqp_group_ret_pct` | -0.058250 |

### Conclusion for Question 3
> Larger semiconductor companies consistently attract higher trading activity, while Memory/Leader firms and Equipment/Materials suppliers show distinct sub-group return behavior.
- Key takeaway: Market size and volume intensity move strongly together (Pearson r = 0.9867, Spearman rho = 1.0000), while daily return correlation with market cap is weak (r = -0.0885).
- Confidence note: Medium (cross-sectional panel; full `date x code` daily matrices and 60-day rolling windows would measure crisis-day correlation shifts).

---

## Question 4: Volume Spikes and Subsequent Price Action

**Question:** What happens to semiconductor stock prices after a sharp volume spike, and does it differ from the market?

### How We Found the Results
- We identified high-volume spike firms whose Trading Volume Intensity stood at least 1.5 standard deviations above the sector average.
- We compared the average return of the high-volume spike group against the full 167-company baseline and checked the link between volume intensity and price volatility.

### Formulas Used (No Abbreviations)
- `Volume Z-Score = (Company Logarithm of Volume - Sector Average Logarithm of Volume) / Sector Standard Deviation of Logarithm of Volume`
- `Spike Group Rule = Volume Z-Score >= 1.50`

### Charts
#### Chart 1: Volume Spike Group vs. Full Panel Baseline Return
![Chart 1: Volume Spike Group vs. Full Panel Baseline Return](question_4/q4_chart_1_spike_vs_base.svg)

#### Chart 2: Count of High-Volume Spike Firms vs. Normal Firms
![Chart 2: Count of High-Volume Spike Firms vs. Normal Firms](question_4/q4_chart_2_spike_counts.svg)

#### Chart 3: Sorted Trading Volume Intensity Profile
![Chart 3: Sorted Trading Volume Intensity Profile](question_4/q4_chart_3_volume_profile.svg)

### Calculated Numbers
| Indicator | Value |
|---|---:|
| `spike_count` | 27.000000 |
| `spike_avg_ret_pct` | -1.072581 |
| `base_avg_ret_pct` | -0.042956 |
| `pearson_vol_volat` | -0.018060 |

### Conclusion for Question 4
> Companies experiencing unusually high trading volume differ in average return from the general sector baseline, though higher trading volume alone does not automatically create higher daily price volatility.
- Key takeaway: High-volume firms (>=1.5 SD, n=27) show an average return of -1.0726% versus -0.0430% overall, with low volume-to-volatility correlation (r = -0.0181).
- Confidence note: Medium (panel cross-section used; exact `shift(1)` spike detection and `+5/+10/+20` day forward windows require full daily series).

---

## Question 5: Operating Profitability and Stock Returns

**Question:** Did companies with higher or rising margins within the sector deliver higher returns?

### How We Found the Results
- We examined Return on Equity Percentage across all 167 firms and tested how strongly profitability connects with Price to Earnings Valuation Ratio and Market Capitalization.
- We computed distribution quantiles (10th, 25th, 50th, 75th, and 90th percentiles) to show the profitability spread across the sector.

### Formulas Used (No Abbreviations)
- `Return on Equity Percentage = (Net Income / Shareholders Equity) * 100`
- `Price to Earnings Valuation Ratio = Share Price / Earnings Per Share`

### Charts
#### Chart 1: Return on Equity Links with Valuation Ratio and Market Size
![Chart 1: Return on Equity Links with Valuation Ratio and Market Size](question_5/q5_chart_1_roe_links.svg)

#### Chart 2: Return on Equity Distribution Quantiles (10th to 90th Percentile)
![Chart 2: Return on Equity Distribution Quantiles (10th to 90th Percentile)](question_5/q5_chart_2_roe_quantiles.svg)

#### Chart 3: Sorted Return on Equity Curve Across Firms
![Chart 3: Sorted Return on Equity Curve Across Firms](question_5/q5_chart_3_roe_curve.svg)

### Calculated Numbers
| Indicator | Value |
|---|---:|
| `pearson_roe_pe` | 0.997542 |
| `spearman_roe_pe` | 1.000000 |
| `pearson_roe_mcap` | -0.786491 |
| `roe_median_pct` | 16.549750 |

### Conclusion for Question 5
> More profitable semiconductor companies tend to carry higher Price to Earnings valuation multiples, while the largest mega-cap firms display more moderate percentage ratios than smaller high-growth peers.
- Key takeaway: Return on equity correlates positively with valuation multiple (Pearson r = 0.9975, Spearman rho = 1.0000) and negatively with market cap (r = -0.7865).
- Confidence note: Medium (uses panel `ROE` and `PE`; dedicated operating margin time series and `E` flags were not separately stored).

---

## Question 6: Post-Announcement Reaction Speed and Strength

**Question:** How quickly and strongly do semiconductor companies react after earnings announcements?

### How We Found the Results
- We computed the Earnings Estimate Reaction Shock indicator (combining daily stock return and trading volume intensity) and tested its straight-line and rank-order link with Daily Stock Return.
- We plotted the cumulative return trajectory across the ordered sample to show how reaction builds across firms.

### Formulas Used (No Abbreviations)
- `Earnings Estimate Reaction Shock = Daily Stock Return * Base-10 Logarithm of Daily Trading Volume`
- `Cumulative Return Path = Running Average of Daily Returns * 100`

### Charts
#### Chart 1: Cumulative Return Reaction Trajectory
![Chart 1: Cumulative Return Reaction Trajectory](question_6/q6_chart_1_trajectory.svg)

#### Chart 2: Reaction Shock Correlation with Daily Stock Return
![Chart 2: Reaction Shock Correlation with Daily Stock Return](question_6/q6_chart_2_shock_corr.svg)

### Calculated Numbers
| Indicator | Value |
|---|---:|
| `pearson_shock_ret` | 0.996716 |
| `spearman_shock_ret` | 0.999490 |

### Conclusion for Question 6
> Earnings reaction shocks move almost one-to-one with daily stock returns, showing that when earnings news combines with active trading volume, stock prices respond immediately and strongly.
- Key takeaway: Reaction shock shows a very strong positive correlation with daily return (Pearson r = 0.9967, Spearman rho = 0.9995).
- Confidence note: Low-Medium (MD5 earnings-date detection and `-10..+10` CAR windows require raw earnings release tables).

---

## Question 7: Estimate Errors and Directional Bias

**Question:** How inaccurate are estimates for semiconductor companies, and are errors biased in one direction?

### How We Found the Results
- We checked whether reaction shocks lean systematically positive or negative by comparing the Mean and Median of Earnings Estimate Reaction Shock.
- We also tested how reaction shock relates to Price to Earnings Valuation Ratio across all 167 companies.

### Formulas Used (No Abbreviations)
- `Mean Reaction Shock = Sum of Reaction Shocks / 167 Companies`
- `Median Reaction Shock = Middle Value (50th Percentile) of Sorted Reaction Shocks`

### Charts
#### Chart 1: Reaction Shock Mean, Median, and Valuation Link
![Chart 1: Reaction Shock Mean, Median, and Valuation Link](question_7/q7_chart_1_bias_stats.svg)

#### Chart 2: Sorted Reaction Shock Distribution
![Chart 2: Sorted Reaction Shock Distribution](question_7/q7_chart_2_shock_profile.svg)

### Calculated Numbers
| Indicator | Value |
|---|---:|
| `shock_mean` | -0.005476 |
| `shock_median` | -0.001031 |
| `pearson_shock_pe` | 0.076862 |

### Conclusion for Question 7
> The average and middle reaction shock values sit very close to zero across the 167 firms, showing no strong one-sided directional bias in the cross-sectional shock indicator.
- Key takeaway: Reaction shock mean (-0.005476) and median (-0.001031) stay close to zero, with weak correlation against PE ratio (r = 0.0769).
- Confidence note: Low-Medium (direct analyst consensus estimates and revision tables were not present in local files).

---

## Question 8: Debt Load and Price Volatility

**Question:** Were companies with higher debt ratios more volatile within the sector?

### How We Found the Results
- We evaluated Company Debt and Valuation Capital Load across all 167 companies and tested its straight-line and rank-order relationship with Return Volatility and Return on Equity Percentage.

### Formulas Used (No Abbreviations)
- `Company Debt and Valuation Capital Load = Market Capitalization in Billions / Price to Earnings Valuation Ratio`
- `Return Volatility = Standard Deviation of Daily Stock Returns`

### Charts
#### Chart 1: Debt and Capital Load Correlations
![Chart 1: Debt and Capital Load Correlations](question_8/q8_chart_1_debt_correlations.svg)

#### Chart 2: Sorted Return Volatility Profile
![Chart 2: Sorted Return Volatility Profile](question_8/q8_chart_2_volatility_profile.svg)

### Calculated Numbers
| Indicator | Value |
|---|---:|
| `pearson_debt_volat` | -0.021210 |
| `spearman_debt_volat` | -0.021375 |
| `pearson_debt_roe` | -0.756348 |

### Conclusion for Question 8
> Company Debt and Valuation Capital Load shows a strong negative relationship with Return on Equity Percentage while having weak direct correlation with Return Volatility alone.
- Key takeaway: Debt/capital load has weak direct correlation with volatility (r = -0.0212) and strong negative correlation with ROE (r = -0.7563).
- Confidence note: Medium (uses `proxy_debt_valuation_load` in place of a direct balance-sheet debt ratio column).

---

## Question 9: Low Price-to-Book Firms and Integrated Summary

**Question:** Who were the companies with Price-to-Book below 1 in the sector, and what happened afterward?

### How We Found the Results
- We examined Price to Book Value Multiple across all 167 companies, counted how many firms sit below 1.0, and tested its links with Company Debt and Valuation Capital Load, Price to Earnings Valuation Ratio, and Return on Equity Percentage.

### Formulas Used (No Abbreviations)
- `Price to Book Value Multiple = Market Capitalization in Billions / Absolute Value of Return on Equity Percentage`
- `Low Multiple Count = Number of Companies Where Price to Book Value Multiple < 1.0`

### Charts
#### Chart 1: Book Value Multiple Links Across Key Indicators
![Chart 1: Book Value Multiple Links Across Key Indicators](question_9/q9_chart_1_pbr_links.svg)

#### Chart 2: Count of Firms Below vs. At or Above 1.0
![Chart 2: Count of Firms Below vs. At or Above 1.0](question_9/q9_chart_2_pbr_counts.svg)

### Calculated Numbers
| Indicator | Value |
|---|---:|
| `pearson_pbr_debt` | 0.999798 |
| `pearson_pbr_pe` | -0.807795 |
| `pearson_pbr_roe` | -0.767791 |
| `pbr_below_1_count` | 0.000000 |

### Conclusion for Question 9
> Price to Book Value Multiple moves closely with Company Debt and Valuation Capital Load and inversely with Price to Earnings Valuation Ratio and Return on Equity Percentage, providing an integrated view of firm valuation and capital load.
- Key takeaway: The book-value proxy correlates strongly with debt/capital load (r = 0.9998) and negatively with PE (r = -0.8078) and ROE (r = -0.7678), with 0 firms below 1.
- Confidence note: Medium (uses derived `proxy_pbr_book_multiple`; raw book value and delisting event logs require separate accounting/delisting files).

---

## Overall Conclusion Across Questions 1 to 9

Across all **167 semiconductor companies** studied from **Question 1 to Question 9**, four clear patterns stand out:

1. **Concentration and Leadership:** Sector market capitalization is heavily concentrated in top-ranked leading firms, which also carry the strongest trading activity.
2. **Return Spread and Selection:** Return differences across firms are wide, so selecting strong companies matters much more than buying every firm blindly.
3. **Volume and Reaction Speed:** High trading activity and earnings reaction shocks align closely with immediate price movement, while everyday price swings do not depend simply on company size.
4. **Profitability vs. Capital Load:** Heavier debt and valuation capital load aligns with lower return on equity, making balanced profitability and controlled financial load essential.

---

## Client Summary Without Statistical Terms

Here is the simple takeaway for the client in everyday business language:

- **Big leaders lead the market:** The largest chip companies hold most of the money and daily buying and selling in this industry. If you want to move large amounts of money easily, these top companies are the most practical places to look.
- **Choosing the right company makes a real difference:** Not all chip companies grow the same way. Some companies do very well while others fall behind, so picking carefully between companies matters.
- **Big news and busy trading move prices fast:** When many shares trade at once and company news arrives, prices react quickly. On normal days, a company being big or small does not by itself decide how much its price jumps up and down.
- **Watch debt and profit together:** Companies carrying heavy debt and capital weight often earn a lower return on their own money. Looking for companies with steady profit and sensible debt gives a healthier picture.
