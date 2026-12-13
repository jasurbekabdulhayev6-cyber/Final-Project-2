# Question 6: Post-Announcement Reaction Speed and Strength

**Question:** How quickly and strongly do semiconductor companies react after earnings announcements?

## Calculation Method and Formula
- Reaction shock proxy (`proxy_estimate_reaction_shock`) correlated with `daily_return` via `Pearson r` and `Spearman rho`.

## Chart and Results
- Chart file: [`../question_6/q6_reaction_trajectory.svg`](../question_6/q6_reaction_trajectory.svg)

- `Shock` vs `Return`: Pearson `r = 0.9967`, Spearman `rho = 0.9995`.

## One-Sentence Summary
Earnings reaction shock has a very strong positive correlation with daily return (Pearson r = 0.9967, Spearman rho = 0.9995).

**Confidence Level:** Low-Medium (MD5 earnings-date detection and `-10..+10` event-window CAR require raw earnings release tables).
