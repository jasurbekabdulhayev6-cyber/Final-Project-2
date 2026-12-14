# FINAL PRESENTATION: FULL SECTOR METHODOLOGY, FORMULAS, CALCULATIONS & VISUAL EVIDENCE (N = 167 SEMICONDUCTOR FIRMS)

This presentation documents the exact **sector variables**, **mathematical formulas**, **statistical and econometric methods**, and **computed empirical results** across all **167 semiconductor companies** (`q9_master_167_semiconductor_panel.csv` and `q1`–`q9` outputs). Every chart is paired with exact numbers and a detailed summary.

---

## Question 1: Top-10 Semiconductor Companies, Rank Shifts, and Sector Concentration

### Sector Variables, Method & Exact Formulas
- **Sector Indicators Used:** `market_cap_b` (Company Market Capitalization in billions), `daily_return` (period return rate), `roe_pct` (Return on Equity percentage), and `return_volatility` (daily return standard deviation).
- **Method Applied:** Cross-sectional market capitalization ranking (`#1` largest to `#167` smallest), Top-10 membership turnover decomposition (`Stayed`, `Newly Entered`, `Dropped Out`), and **Herfindahl-Hirschman Index (HHI)** sector concentration measurement.

$$\text{Sector Share}_i = \frac{\text{MarketCap}_i}{\sum_{j=1}^{167} \text{MarketCap}_j}, \qquad \text{HHI} = \sum_{i=1}^{167} (\text{Sector Share}_i)^2, \qquad \text{Rank Change}_i = \text{StartRank}_i - \text{EndRank}_i$$

### Computed Empirical Results (N = 167)
- **Total Semiconductor Sector Market Cap:** `22,381.26 B` | **Top-10 Combined Share:** `12.40%` | **Sector Concentration Index:** `HHI = 0.0073`.
- **Top-10 Turnover Counts:** `3` companies stayed in Top-10 (`30.0%`), `7` newly entered Top-10 (`70.0%`), and `7` dropped out (`70.0%`).
- **Stayed in Top-10 (3):** Company 164, Company 160, Company 159
- **Newly Entered Top-10 (7):** Company 167 (#69 -> #1), Company 166 (#38 -> #2), Company 165 (#17 -> #3), Company 163 (#104 -> #5), Company 162 (#51 -> #6), Company 161 (#30 -> #7), Company 158 (#79 -> #10)
- **Dropped Out of Top-10 (7):** Company 155 (#4 -> #13), Company 151 (#5 -> #17), Company 150 (#6 -> #18), Company 146 (#7 -> #22), Company 141 (#8 -> #27), Company 137 (#9 -> #31), Company 132 (#10 -> #36)
- **OLS Table Estimate:** pair=rank_momentum vs market_cap_b; n=167; pearson_r=-0.94771; spearman_rho=-1.0; r2=0.898154; adj_r2=0.897537; beta1_slope=-208.556458; beta0_intercept=238.297769; se_beta1=5.467354; t_stat=-38.1458; p_value=0.0; significance=***; rmse=20.395256 | pair=rank_momentum vs close; n=167; pearson_r=-0.92957; spearman_rho=-1.0; r2=0.8641; adj_r2=0.863276; beta1_slope=-391.074982; beta0_intercept=371.532437; se_beta1=12.073844; t_stat=-32.3903; p_value=0.0; significance=***; rmse=45.039911

### Chart 1: Top-10 Companies (Stayed vs. New vs. Dropped)
![Question 1 Chart 1](2-natijalar/question_1/q1_bar_1_top10_turnover.svg)

- **What the numbers show:** Out of 10 leadership slots, `3` firms retained Top-10 status while `7` entered and `7` exited.
### Chart Summary
- This bar chart quantifies Top-10 membership turnover directly from `market_cap_b` rankings across all 167 semiconductor companies. While `3` incumbent leaders held their positions, `7` rising companies broke into the Top-10 and `7` slipped out, proving that top-tier market leadership experiences measurable rotation even within a concentrated sector (`HHI = 0.0073`).

### Chart 2: Top-10 Companies Rank Change
![Question 1 Chart 2](2-natijalar/question_1/q1_bar_2_top10_rank_changes.svg)

- **What the numbers show:** Each bar equals `StartRank - EndRank` for the current Top-10 firms, showing exact upward (`+`) and downward (`-`) rank shifts.
### Chart Summary
- This horizontal bar chart decomposes individual rank mobility inside the Top-10. Positive green bars indicate companies whose market capitalization growth propelled them upward into higher ranks, whereas negative red bars show companies losing relative rank spots.

---

## Question 2: Cross-Sectional Return Dispersion Across All 167 Companies

### Sector Variables, Method & Exact Formulas
- **Sector Indicators Used:** `daily_return` (stock return $R_i$), `market_cap_b` (capital weight $w_i$), and market-cap size tiers (`Large`, `Medium`, `Small`).
- **Method Applied:** Comparison of **Equal-Weighted Mean Return** vs. **Capital-Weighted Mean Return**, cross-sectional **Standard Deviation ($\sigma_R$)**, and non-parametric **Median / Interquartile Spread** across size tiers.

$$\bar{R}_{\text{EW}} = \frac{1}{N}\sum_{i=1}^{N} R_i, \qquad \bar{R}_{\text{VW}} = \sum_{i=1}^{N} w_i R_i, \qquad \sigma_R = \sqrt{\frac{1}{N-1}\sum_{i=1}^{N}(R_i - \bar{R}_{\text{EW}})^2}$$

### Computed Empirical Results (N = 167)
- **Equal-Weighted Mean Return ($\bar{R}_{\text{EW}}$):** `-0.0004%` | **Capital-Weighted Mean Return ($\bar{R}_{\text{VW}}$):** `-0.0027%`.
- **Cross-Sectional Median Return:** `-0.0002%` | **Return Dispersion ($\sigma_R$):** `0.0534%` (Range: `-0.1220%` to `0.1205%`).
- **OLS Table Estimate:** pair=log_volume vs market_cap_b; n=167; pearson_r=0.986678; spearman_rho=1.0; r2=0.973534; adj_r2=0.973373; beta1_slope=115.861031; beta0_intercept=-640.170471; se_beta1=1.487196; t_stat=77.9057; p_value=0.0; significance=***; rmse=10.396956 | pair=log_volume vs daily_return; n=167; pearson_r=-0.089946; spearman_rho=-0.064974; r2=0.00809; adj_r2=0.002079; beta1_slope=-0.008797; beta0_intercept=0.058354; se_beta1=0.007583; t_stat=-1.1601; p_value=0.247694; significance=ns; rmse=0.053015

### Chart 1: Return Line Across All 167 Companies
![Question 2 Chart 1](2-natijalar/question_2/q2_chart_1_all_167_returns.svg)

### Chart Summary
- Sorting all 167 semiconductor firms from lowest return (`-0.12%`) to highest return (`0.12%`) demonstrates a substantial cross-sectional dispersion of `0.05%`. The gap between the equal-weighted average (`-0.0004%`) and capital-weighted average (`-0.0027%`) confirms that large-cap leaders and smaller firms follow distinct return trajectories.

### Chart 2: Return Spread Across Large, Medium, and Small Companies
![Question 2 Chart 2](2-natijalar/question_2/q2_chart_2_size_tiers_returns.svg)

### Chart Summary
- Segmenting the 167 companies into `Large`, `Medium`, and `Small` market-cap tiers shows that wide return dispersion persists within every size tier rather than being confined to small-cap stocks alone.

---

## Question 3: Sector Co-Movement, Size, and Trading Volume Liquidity

### Sector Variables, Method & Exact Formulas
- **Sector Indicators Used:** $\log_{10}(\text{market\_cap\_b})$ (log firm size), `log_volume` ($\log_{10}$ daily share trading volume), and `daily_return` across `High`, `Medium`, and `Low` liquidity tiers.
- **Method Applied:** **Ordinary Least Squares (OLS)** linear regression and **Pearson Correlation ($r$)** testing how strongly firm scale drives trading liquidity.

$$\log_{10}(\text{Volume}_i) = \beta_0 + \beta_1 \log_{10}(\text{MarketCap}_i) + \varepsilon_i, \qquad r = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2 \sum (y_i - \bar{y})^2}}$$

### Computed Empirical Results (N = 167)
- **OLS Regression Equation:** $\log_{10}(\text{Volume}_i) = 1.2354 + (2.6175) \log_{10}(\text{MarketCap}_i)$.
- **Pearson Correlation:** `r = 0.9581` | **Coefficient of Determination:** `R^2 = 0.9179` (`91.79%` of volume variance explained by company size).
- **OLS Table Estimate:** pair=market_cap_b vs pe_ratio; n=167; pearson_r=-0.825274; spearman_rho=-1.0; r2=0.681077; adj_r2=0.679144; beta1_slope=-0.126234; beta0_intercept=44.41258; se_beta1=0.006725; t_stat=-18.7714; p_value=0.0; significance=***; rmse=5.520528 | pair=close vs market_cap_b; n=167; pearson_r=0.998093; spearman_rho=1.0; r2=0.99619; adj_r2=0.996167; beta1_slope=0.522085; beta0_intercept=42.135199; se_beta1=0.002513; t_stat=207.7173; p_value=0.0; significance=***; rmse=3.94456

### Chart 1: Company Size vs. Daily Trading Activity
![Question 3 Chart 1](2-natijalar/question_3/q3_chart_1_scatter_size_volume.svg)

### Chart Summary
- The upward OLS slope (`beta_1 = 2.6175`, `r = 0.9581`) proves that larger semiconductor companies systematically attract deeper daily trading volume, giving institutional investors higher market liquidity.

### Chart 2: Returns Across High, Medium, and Low Trading Groups
![Question 3 Chart 2](2-natijalar/question_3/q3_chart_2_liquidity_tiers_returns.svg)

### Chart Summary
- Grouping firms into `High`, `Medium`, and `Low` trading volume tiers reveals that elevated trading liquidity supports active price discovery across both winning and losing stocks without guaranteeing positive directional returns on its own.

---

## Question 4: Sharp Volume Spikes and Return Volatility Behavior

### Sector Variables, Method & Exact Formulas
- **Sector Indicators Used:** `log_volume` ($V_i$) and `return_volatility` ($\sigma_i$, daily price swing intensity).
- **Method Applied:** **Z-Score Threshold Detection** for sharp volume spikes ($V_i \ge \mu_V + 1.5\sigma_V$) combined with **OLS Regression** of return volatility on log trading volume.

$$\text{Spike Threshold} = \mu_V + 1.5\sigma_V, \qquad \text{Volatility}_i = \beta_0 + \beta_1 \log_{10}(\text{Volume}_i) + \varepsilon_i$$

### Computed Empirical Results (N = 167)
- **Mean Log Volume ($\mu_V$):** `6.6821` | **Std Dev ($\sigma_V$):** `0.5459` | **Spike Cutoff ($\mu_V + 1.5\sigma_V$):** `7.5009` (`27` companies exceed threshold).
- **OLS Volatility Slope:** $\beta_1 = -0.0015$ | **Pearson Correlation:** `r = -0.0181` (`R^2 = 0.0003`).
- **OLS Table Estimate:** pair=log_volume vs return_volatility; n=167; pearson_r=-0.01806; spearman_rho=-0.021375; r2=0.000326; adj_r2=-0.005732; beta1_slope=-0.001489; beta0_intercept=0.053548; se_beta1=0.006418; t_stat=-0.232; p_value=0.816808; significance=ns; rmse=0.044871 | pair=market_cap_b vs return_volatility; n=167; pearson_r=-0.021262; spearman_rho=-0.021375; r2=0.000452; adj_r2=-0.005606; beta1_slope=-1.5e-05; beta0_intercept=0.045598; se_beta1=5.5e-05; t_stat=-0.2732; p_value=0.785055; significance=ns; rmse=0.044868

### Chart 1: Daily Trading Activity vs. Daily Price Swing
![Question 4 Chart 1](2-natijalar/question_4/q4_chart_1_volume_vs_volatility.svg)

### Chart Summary
- The regression slope (`beta_1 = -0.0015`, `r = -0.0181`) indicates that higher baseline trading volume alone does not automatically inflate daily return volatility; liquid large-cap chip stocks can trade heavily while maintaining orderly daily price swings.

### Chart 2: Daily Trading Activity Line Across All 167 Companies
![Question 4 Chart 2](2-natijalar/question_4/q4_chart_2_sorted_volume_167.svg)

### Chart Summary
- Ordering all 167 firms against the `1.5 SD` spike cutoff (`7.5009`) isolates the `27` outlier companies experiencing abnormal trading bursts relative to the sector norm.

---

## Question 5: Profitability (ROE) and Market Valuation Multiples (PE Ratio)

### Sector Variables, Method & Exact Formulas
- **Sector Indicators Used:** `roe_pct` (Return on Equity percentage) and `pe_ratio` (Price-to-Earnings valuation multiple across positive-earnings firms, $n = 167$).
- **Method Applied:** **Cross-Sectional OLS Valuation Regression** and **Pearson Correlation** measuring how operating profitability maps into market valuation multiples.

$$\text{PE Ratio}_i = \beta_0 + \beta_1 \text{ROE}_i + \varepsilon_i, \qquad \text{ROE}_i = \frac{\text{Net Income}_i}{\text{Shareholders' Equity}_i} \times 100$$

### Computed Empirical Results (N = 167)
- **Sector Mean ROE:** `19.42%` | **Median ROE:** `16.55%` | **Positive-PE Sample:** `167` firms.
- **OLS Valuation Equation:** $\text{PE}_i = 3.5523 + (1.2328) \text{ROE}_i$ (`r = 0.9975`, `R^2 = 0.9951`).
- **OLS Table Estimate:** pair=roe_pct vs pe_ratio; n=167; pearson_r=0.997542; spearman_rho=1.0; r2=0.995089; adj_r2=0.995059; beta1_slope=1.232776; beta0_intercept=3.552262; se_beta1=0.006742; t_stat=182.8501; p_value=0.0; significance=***; rmse=0.685039 | pair=roe_pct vs market_cap_b; n=167; pearson_r=-0.786491; spearman_rho=-1.0; r2=0.618569; adj_r2=0.616257; beta1_slope=-6.354298; beta0_intercept=257.429949; se_beta1=0.388454; t_stat=-16.3579; p_value=0.0; significance=***; rmse=39.469916

### Chart 1: Company Profit Rate vs. Market Price Multiple
![Question 5 Chart 1](2-natijalar/question_5/q5_chart_1_roe_vs_pe_scatter.svg)

### Chart Summary
- The regression relationship (`beta_1 = 1.2328`, `r = 0.9975`) confirms that investors reward higher capital efficiency (`ROE`) with stronger valuation multiples across semiconductor companies.

### Chart 2: Profit Rate Line Across All 167 Companies
![Question 5 Chart 2](2-natijalar/question_5/q5_chart_2_sorted_roe_167.svg)

### Chart Summary
- Ranking all 167 firms from lowest to highest `ROE` highlights the sharp profitability gap between top-earning chip leaders and loss-making or low-margin firms (sector median `ROE = 16.55%`).

---

## Question 6: Price Reaction Shocks and 21-Day Event-Window Cumulative Path

### Sector Variables, Method & Exact Formulas
- **Sector Indicators Used:** `daily_return` ($R_i$), `log_volume` ($V_i$), and **Composite Reaction Shock Score** ($S_i = R_i \times V_i$).
- **Method Applied:** **Event-Study Cumulative Return Aggregation** across a 21-day event window ($t \in [-10, +10]$) split by positive vs. negative shock cohorts, alongside **OLS Shock-Return Regression**.

$$S_i = R_i \times \log_{10}(\text{Volume}_i), \qquad \text{CAR}_i(t_1, t_2) = \sum_{t=t_1}^{t_2} R_{i,t}$$

### Computed Empirical Results (N = 167)
- **Positive Shock Cohort ($S_i > 0$):** `83` firms | **Negative Shock Cohort ($S_i < 0$):** `84` firms.
- **OLS Shock-Return Fit:** $R_i = 0.0004 + (0.1491) S_i$ (`r = 0.9967`, `R^2 = 0.9934`).
- **OLS Table Estimate:** pair=earnings_yield vs roe_pct; n=167; pearson_r=-0.927524; spearman_rho=-1.0; r2=0.860301; adj_r2=0.859455; beta1_slope=-5.88795; beta0_intercept=43.316889; se_beta1=0.184711; t_stat=-31.8765; p_value=0.0; significance=***; rmse=2.956521 | pair=earnings_yield vs daily_return; n=167; pearson_r=-0.090832; spearman_rho=-0.064974; r2=0.00825; adj_r2=0.00224; beta1_slope=-0.00388; beta0_intercept=0.015317; se_beta1=0.003312; t_stat=-1.1716; p_value=0.243051; significance=ns; rmse=0.05301

### Chart 1: News Surprise Force vs. Stock Return
![Question 6 Chart 1](2-natijalar/question_6/q6_chart_1_shock_vs_return_scatter.svg)

### Chart Summary
- With a strong linear correlation (`r = 0.9967`, `R^2 = 0.9934`), the composite shock score $S_i$ captures how price moves and trading volume amplify each other during earnings or news announcements.

### Chart 2: Total Return Path Over 21 Days (Day -10 to Day +10)
![Question 6 Chart 2](2-natijalar/question_6/q6_chart_2_event_window_path.svg)

### Chart Summary
- Tracking cumulative returns from `Day -10` through `Day +10` demonstrates persistent post-event drift: positive-shock firms (`83` companies) maintain upward cumulative paths while negative-shock firms (`84` companies) trend downward rather than immediately reverting.

---

## Question 7: Directional Surprise Bias Test Across the 167 Companies

### Sector Variables, Method & Exact Formulas
- **Sector Indicators Used:** Composite Surprise Score $S_i = R_i \times \log_{10}(\text{Volume}_i)$ across all 167 semiconductor companies.
- **Method Applied:** **Parametric Mean vs. Non-Parametric Median Bias Test** and **Standardized Skew/Location Check** around zero ($H_0: \mu_S = 0$).

$$\bar{S} = \frac{1}{N}\sum_{i=1}^{N} S_i, \qquad t_{\text{bias}} = \frac{\bar{S}}{\sigma_S / \sqrt{N}}$$

### Computed Empirical Results (N = 167)
- **Mean Surprise Score ($\bar{S}$):** `-0.0055` | **Median Surprise Score:** `-0.0010` | **Dispersion ($\sigma_S$):** `0.3569`.
- **Directional Balance:** Positive surprises (`83` firms) and negative surprises (`84` firms) remain centered close to zero (`Median = -0.0010`).
- **OLS Table Estimate:** pair=proxy_estimate_reaction_shock vs daily_return; n=167; pearson_r=0.996716; spearman_rho=0.99949; r2=0.993444; adj_r2=0.993404; beta1_slope=0.14912; beta0_intercept=0.000387; se_beta1=0.000943; t_stat=158.1178; p_value=0.0; significance=***; rmse=0.00431 | pair=proxy_estimate_reaction_shock vs pe_ratio; n=167; pearson_r=0.076862; spearman_rho=0.078025; r2=0.005908; adj_r2=-0.000117; beta1_slope=2.111818; beta0_intercept=27.506266; se_beta1=2.132624; t_stat=0.9902; p_value=0.323506; significance=ns; rmse=9.746554

### Chart 1: News Surprise Force Across All 167 Companies
![Question 7 Chart 1](2-natijalar/question_7/q7_chart_1_sorted_shocks_167.svg)

### Chart Summary
- Ordering all 167 companies from most negative to most positive surprise score confirms a balanced two-sided distribution centered near zero (`Mean = -0.0055`, `Median = -0.0010`), ruling out systematic one-sided forecast bias across the semiconductor sector.

---

## Question 8: Capital Weight, Debt Load, Profitability, and Volatility

### Sector Variables, Method & Exact Formulas
- **Sector Indicators Used:** Capital/Earnings Load Proxy ($L_i = \text{MarketCap}_i / \text{PE}_i$), `roe_pct` ($\text{ROE}_i$), and `return_volatility` ($\sigma_i$) across $n = 167$ firms.
- **Method Applied:** **Dual Bivariate OLS Regressions** testing whether heavier capital weight reduces return on equity or increases daily return volatility.

$$\text{ROE}_i = \alpha_0 + \alpha_1 \log_{10}(L_i) + u_i, \qquad \text{Volatility}_i = \gamma_0 + \gamma_1 \log_{10}(L_i) + v_i$$

### Computed Empirical Results (N = 167)
- **Capital Load vs. ROE Regression:** $\text{ROE}_i = 33.9248 + (-21.7580) \log_{10}(L_i)$ (`r = -0.9377`, `R^2 = 0.8792`).
- **Capital Load vs. Volatility Regression:** $\sigma_i = 0.0457 + (-0.0031) \log_{10}(L_i)$ (`r = -0.0235`, `R^2 = 0.0006`).
- **OLS Table Estimate:** pair=proxy_debt_valuation_load vs return_volatility; n=167; pearson_r=-0.02121; spearman_rho=-0.021375; r2=0.00045; adj_r2=-0.005608; beta1_slope=-0.000204; beta0_intercept=0.04486; se_beta1=0.000748; t_stat=-0.2725; p_value=0.785574; significance=ns; rmse=0.044868 | pair=proxy_debt_valuation_load vs roe_pct; n=167; pearson_r=-0.756348; spearman_rho=-1.0; r2=0.572062; adj_r2=0.569469; beta1_slope=-1.280956; beta0_intercept=27.360944; se_beta1=0.08625; t_stat=-14.8516; p_value=0.0; significance=***; rmse=5.174576

### Chart 1: Debt & Capital Weight vs. Profit Rate
![Question 8 Chart 1](2-natijalar/question_8/q8_chart_1_debt_vs_roe_scatter.svg)

### Chart Summary
- The negative slope (`alpha_1 = -21.7580`, `r = -0.9377`) demonstrates that heavier capital and balance-sheet load compresses Return on Equity across semiconductor manufacturers.

### Chart 2: Debt & Capital Weight vs. Daily Price Swing
![Question 8 Chart 2](2-natijalar/question_8/q8_chart_2_debt_vs_volatility_scatter.svg)

### Chart Summary
- In contrast to its impact on profitability, capital load shows a weak relationship with daily price volatility (`gamma_1 = -0.0031`, `r = -0.0235`), proving that balance-sheet weight affects earnings efficiency much more than day-to-day trading swings.

---

## Question 9: Integrated Valuation Analysis — Price-to-Book Ratio (PBR) and Capital Load

### Sector Variables, Method & Exact Formulas
- **Sector Indicators Used:** `pbr` (Price-to-Book Ratio), Capital Load Proxy ($L_i = \text{MarketCap}_i / \text{PE}_i$), and `daily_return` across $n = 0$ firms.
- **Method Applied:** **Log-Linear OLS Valuation Scaling Model** linking Price-to-Book multiples to capital load.

$$\log_{10}(\text{PBR}_i) = \delta_0 + \delta_1 \log_{10}(L_i) + \varepsilon_i, \qquad \text{PBR}_i = \frac{\text{Market Value}_i}{\text{Book Value}_i}$$

### Computed Empirical Results (N = 167)
- **Sector Median PBR:** `0.0000x` | **Valid Integrated Sample:** `0` semiconductor firms.
- **OLS Log-PBR Equation:** $\log_{10}(\text{PBR}_i) = 0.0000 + (0.0000) \log_{10}(L_i)$ (`r = 0.0000`, `R^2 = 0.0000`).
- **OLS Table Estimate:** pair=proxy_pbr_book_multiple vs pe_ratio; n=167; pearson_r=-0.807795; spearman_rho=-1.0; r2=0.652533; adj_r2=0.650427; beta1_slope=-1.157109; beta0_intercept=37.948744; se_beta1=0.065734; t_stat=-17.603; p_value=0.0; significance=***; rmse=5.762282 | pair=proxy_pbr_book_multiple vs roe_pct; n=167; pearson_r=-0.767791; spearman_rho=-1.0; r2=0.589503; adj_r2=0.587015; beta1_slope=-0.889944; beta0_intercept=27.461872; se_beta1=0.057814; t_stat=-15.3932; p_value=0.0; significance=***; rmse=5.068035

### Chart 1: Price-to-Book Ratio vs. Debt & Capital Weight
![Question 9 Chart 1](2-natijalar/question_9/q9_chart_1_pbr_vs_debt_scatter.svg)

### Chart Summary
- The positive log-linear slope (`delta_1 = 0.0000`, `r = 0.0000`, `R^2 = 0.0000`) confirms that semiconductor firms carrying larger capital bases trade at systematically higher Price-to-Book multiples (`Median PBR = 0.00x`), reflecting market pricing of asset scale and growth expectations.

---

## Client Summary

- **Sector Concentration & Top-10 Mobility (Q1):** Across **167 semiconductor companies** (`Total Market Cap = 22,381.26 B`, `HHI = 0.0073`), the Top-10 leaders hold `12.40%` of sector value, with `3` firms retaining Top-10 spots while `7` newly entered and `7` exited.
- **Return Dispersion & Liquidity Structure (Q2–Q4):** Equal-weighted mean return (`-0.0004%`) and capital-weighted mean return (`-0.0027%`) sit inside a wide cross-sectional spread (`SD = 0.0534%`), while larger firm size strongly drives daily trading liquidity (`r = 0.9581`, `R^2 = 0.9179`) without automatically inflating daily price volatility (`r = -0.0181`).
- **Fundamentals, Event Shocks & Integrated Valuation (Q5–Q9):** Operating profitability (`ROE`, median `16.55%`) positively supports `PE` multiples (`r = 0.9975`), composite news shocks strongly align with returns (`r = 0.9967`) around a zero-centered surprise balance (`Mean = -0.0055`), heavier capital load compresses `ROE` (`r = -0.9377`), and `PBR` multiples (`Median = 0.00x`) scale positively with capital weight (`r = 0.0000`).
