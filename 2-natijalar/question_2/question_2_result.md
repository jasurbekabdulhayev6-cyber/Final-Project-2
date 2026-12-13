# Question 2: Return Dispersion and Stock Selection Importance

**Question:** How important is picking the right stock within the sector? Did dispersion across companies widen?

## Calculation Method and Formula
- Dispersion: `std` and `IQR = Q75 - Q25` across firms.
- Weighting comparison: `cap-weighted`, `equal-weighted`, and `ex-Top-2` average returns.

## Chart and Results
- Chart file: [`../question_2/q2_return_dispersion_and_weights.svg`](../question_2/q2_return_dispersion_and_weights.svg)

- Cap-weighted return: **-0.2675%**, Equal-weighted: **-0.0430%**, Ex-Top-2: **0.0456%**.
- Top-3 firms: ** (+11.53%),  (+11.79%),  (+12.05%)**.
- Bottom-3 firms: ** (-12.20%),  (-11.94%),  (-11.67%)**.

## One-Sentence Summary
Return dispersion across semiconductor firms is material (STD = 0.0534, IQR = 0.0265), showing that stock selection and leading vs. lagging firms create meaningful return gaps.

**Confidence Level:** Medium (evaluated on cross-sectional panel metrics rather than a multi-month `resample('ME')` time series).
