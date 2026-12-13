# Q9: Recalculated Master Report (167 Semiconductor Companies)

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


## Complete JSON Summary

```json
{
  "status": "recalculated_from_extracted_numeric_columns_167_semiconductors",
  "question_en": "Among the 167 companies in the Semiconductors and semiconductor equipment sector (KOSPI), how do financial leverage/debt ratios, earnings estimate errors or announcement reactions, and return volatility relate to one another?",
  "period": "2024-03-27 to 2026-09-02",
  "focus_sector": "Semiconductors and semiconductor equipment",
  "exclusive_167_scope": true,
  "companies_count": 167,
  "total_catalog_companies": 4836,
  "sector_share_pct": 3.4533,
  "market_breakdown": {
    "KOSPI": 167
  },
  "formulas_used": {
    "firm_mean": "mean_i = (1 / n_i) * sum_{t=1}^{n_i} x_{i,t}",
    "pearson_r": "r = sum((x_i - mean_x)*(y_i - mean_y)) / sqrt(sum((x_i - mean_x)^2) * sum((y_i - mean_y)^2))",
    "ols_linear_fit": "y_hat = b0 + b1 * x, where b1 = sum((x_i - mean_x)*(y_i - mean_y)) / sum((x_i - mean_x)^2) and b0 = mean_y - b1 * mean_x",
    "r_squared": "R^2 = r^2"
  },
  "numeric_extraction": {
    "total_numeric_observations": 3,
    "source_files_with_numeric_rows": 2,
    "firms_with_numeric_metrics": 1,
    "source_files_detail": [
      {
        "file": "Final-Project-GitHub\\TOTAL RESULT\\q5_9_numeric_summary.csv",
        "numeric_rows_extracted": 1,
        "matched_columns": [
          "std"
        ]
      },
      {
        "file": "Final-Project-GitHub\\TOTAL RESULT\\q7_correlation_matrix.csv",
        "numeric_rows_extracted": 2,
        "matched_columns": [
          "daily_return"
        ]
      }
    ]
  },
  "empirical_relationships": {
    "debt_vs_volatility_or_return": {
      "n": 0,
      "pearson_r": null,
      "r2": null,
      "slope": null,
      "intercept": null
    },
    "est_error_or_reaction_vs_volatility_or_return": {
      "n": 0,
      "pearson_r": null,
      "r2": null,
      "slope": null,
      "intercept": null
    },
    "debt_vs_est_error_or_reaction": {
      "n": 0,
      "pearson_r": null,
      "r2": null,
      "slope": null,
      "intercept": null
    },
    "debt_tertile_table": []
  },
  "firm_numeric_table_sample": [
    {
      "firm": "000990",
      "debt_mean": null,
      "est_or_reaction_mean": null,
      "vol_or_ret_mean": 32.262149,
      "n_debt": 0,
      "n_err_react": 0,
      "n_vol_ret": 3
    }
  ]
}
```
