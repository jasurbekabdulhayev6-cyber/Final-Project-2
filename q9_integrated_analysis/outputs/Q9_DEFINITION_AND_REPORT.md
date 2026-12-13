# Q9: Recalculated Numeric Analysis (167 Semiconductor Companies)

![Q9 Summary Chart](q9_summary_chart.svg)

## 1. Research Question
> **Among the 167 companies in the Semiconductors and semiconductor equipment sector (KOSPI), how do financial leverage/debt ratios, earnings estimate errors or announcement reactions, and return volatility relate to one another?**

## 2. Formulas Used
- **Firm Mean:** `mean_i = (1 / n_i) * sum_{t=1}^{n_i} x_{i,t}`
- **Pearson Correlation:** `r = sum((x_i - mean_x)*(y_i - mean_y)) / sqrt(sum((x_i - mean_x)^2) * sum((y_i - mean_y)^2))`
- **OLS Linear Regression:** `y_hat = b0 + b1 * x, where b1 = sum((x_i - mean_x)*(y_i - mean_y)) / sum((x_i - mean_x)^2) and b0 = mean_y - b1 * mean_x`
- **Coefficient of Determination:** `R^2 = r^2`

## 3. Numeric Extraction Summary (167 Semiconductor Firms)
- **Extracted Numeric Observations:** **`3`** across **`2`** source files and **`1`** semiconductor companies (full table saved to `q9_numeric_firm_table.csv`).

## 4. Pairwise Empirical Relationships

| Pair | N Firms | Pearson r | R^2 | Slope (b1) | Intercept (b0) |
| --- | --- | --- | --- | --- | --- |
| Debt vs. Vol/Ret | `0` | `None` | `None` | `None` | `None` |
| EstErr/Reaction vs. Vol/Ret | `0` | `None` | `None` | `None` | `None` |
| Debt vs. EstErr/Reaction | `0` | `None` | `None` | `None` | `None` |

## 5. Debt Tier Table (Debt vs. Volatility/Return)

| Debt Tier | N Firms | Avg Debt | Avg Vol/Return |
| --- | --- | --- | --- |
| No paired debt & vol/ret numeric rows found | - | - | - |

## 6. Numeric Firm Table Sample (First 30 Firms)

| Firm | Debt Mean | EstErr/Reaction Mean | Vol/Return Mean | Counts (D/E/V) |
| --- | --- | --- | --- | --- |
| `000990` | `None` | `None` | `32.262149` | `0/0/3` |
