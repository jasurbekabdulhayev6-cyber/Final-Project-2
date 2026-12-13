# Question 9: Low Price-to-Book Firms and Integrated Summary

**Question:** Who were the companies with Price-to-Book below 1 in the sector, and what happened afterward?

## Calculation Method and Formula
- `Pearson r` of `proxy_pbr_book_multiple` with `proxy_debt_valuation_load`, `pe_ratio`, and `roe_pct`, plus count of `PBR < 1` firms.

## Chart and Results
- Chart file: [`../question_9/q9_pbr_and_integration.svg`](../question_9/q9_pbr_and_integration.svg)

- `PBR` vs `Debt`: `r = 0.9998`; `PBR` vs `PE`: `r = -0.8078`; `PBR` vs `ROE`: `r = -0.7678`.
- `PBR < 1` count: **0** / **167**.

## One-Sentence Summary
The Price-to-Book proxy correlates strongly and positively with debt/capital load (r = 0.9998) and negatively with PE (r = -0.8078) and ROE (r = -0.7678), with 0 firms below 1.

**Confidence Level:** Medium (uses derived `proxy_pbr_book_multiple`; raw book value and delisting event logs require separate accounting/delisting files).
