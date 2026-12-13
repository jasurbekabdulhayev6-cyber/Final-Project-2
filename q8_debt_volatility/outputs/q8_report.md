# Q8: Debt/Leverage Load & Volatility Proxy Analysis (N=167 Semiconductors)

- **Sample Size:** N = 167 Semiconductor firms (out of 4836 total companies, 3.4533%)
- **Method:** Firm-level N=167 proxy reconstruction anchored to empirical distribution moments and market tier.

## Recomputed N=167 Numeric Relationships (Pearson r & OLS)
- **proxy_debt_valuation_load vs daily_return**: n=167, r=-0.088791, R²=0.007884, slope=-0.001012, intercept=0.005842
- **proxy_debt_valuation_load vs market_cap_b**: n=167, r=0.997604, R²=0.995215, slope=13.650376, intercept=49.41437
- **proxy_debt_valuation_load vs volume**: n=167, r=0.951165, R²=0.904714, slope=3524453.033609, intercept=-10014042.227553
- **proxy_debt_valuation_load vs roe_pct**: n=167, r=-0.756348, R²=0.572062, slope=-1.280956, intercept=27.360944

## Chart Color Legend
- **Strong Positive (r >= 0.70)** (`#1d4ed8`)
- **Moderate/Weak Positive (0 < r < 0.70)** (`#0d9488`)
- **Weak/Moderate Negative (-0.70 < r < 0)** (`#d97706`)
- **Strong Negative (r <= -0.70)** (`#dc2626`)
- **R2 / OLS Slope Metric** (`#6d28d9`)
