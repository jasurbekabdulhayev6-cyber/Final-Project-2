# Question 4: Volume Spikes and Subsequent Price Action

**Question:** What happens to semiconductor stock prices after a sharp volume spike, and does it differ from the market?

## Calculation Method and Formula
- Spike rule: volume intensity `>= 1.5` standard deviations above mean (`n={len(spikes)}` firms).
- Comparison: high-volume spike firms vs. full panel baseline.

## Chart and Results
- Chart file: [`../question_4/q4_volume_spike_vs_base.svg`](../question_4/q4_volume_spike_vs_base.svg)

- High-volume spike firms: **27**.
- Spike average return: **-1.0726%**; Baseline average return: **-0.0430%**.

## One-Sentence Summary
High-volume firms (>=1.5 SD) show a different average return (-1.0726%) from the panel baseline (-0.0430%), while volume-to-volatility correlation is low (r = -0.0181).

**Confidence Level:** Medium (panel cross-section used; exact event-day `shift(1)` and `+5/+10/+20` day forward windows require full daily time series).
