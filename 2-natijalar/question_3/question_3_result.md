# Question 3: Co-Movement and Sub-Group Relationships

**Question:** How strongly do semiconductor companies move together with each other and with the broader market?

## Calculation Method and Formula
- Correlations: `Pearson r` and `Spearman rho`.
- Sub-groups: memory/leader group (`n={len(mem_firms)}`) vs. equipment/materials group (`n={len(eqp_firms)}`).

## Chart and Results
- Chart file: [`../question_3/q3_comovement_correlations.svg`](../question_3/q3_comovement_correlations.svg)

- Memory/leader group (`55` firms) mean return: **0.6709%**.
- Equipment/materials group (`56` firms) mean return: **-0.0583%**.

## One-Sentence Summary
Market size and trading volume intensity show a strong positive link (Pearson r = 0.9867, Spearman rho = 1.0000), whereas daily returns show weak correlation with market size (r = -0.0885).

**Confidence Level:** Medium (cross-sectional panel evaluation; daily `date x code` heatmaps and 60-day rolling windows require full multi-day return matrices).
