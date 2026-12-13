# Q3: Cross-Sector Correlations & Semiconductors (167 Companies)

## 1. Core Q3 Findings
- **Overall pairwise correlation (CI95):** `0.5669` `[0.5615, 0.5723]`
- **Sharp market move days correlation (CI95, `n_pairs=2628`):** `0.8275` `[0.8236, 0.8314]`
- **Ordinary days correlation (CI95, `n_pairs=2628`):** `0.3266` `[0.3213, 0.3319]`
- **Takeaway:** Cross-sector co-movement is substantially higher on sharp market move days (`0.8275`) than on ordinary days (`0.3266`).

## 2. Focus Sector Breakdown: Semiconductors and semiconductor equipment
- **Exact `sector_en` count:** **167** out of **4836** companies (**3.4533%**)
- **Why 167 vs 240?** `167` is the exact count in `sector_en`; `80` additional rows match `semiconductor` in `name_en` (total `240` across all columns).
- **Exported full list:** `q3_semiconductors_167.csv`

### First 15 Companies in Semiconductors (167)
- `000660` | `SK Hynix` | `KOSPI`
- `000990` | `DB HiTek` | `KOSPI`
- `003160` | `DI` | `KOSPI`
- `005930` | `Samsung Electronics` | `KOSPI`
- `005935` | `Samsung Electronics` | `KOSPI`
- `006200` | `Korea Electronic Holdings` | `KOSPI`
- `011930` | `Shinsung ENG` | `KOSPI`
- `025560` | `future industry` | `KOSPI`
- `029460` | `KC` | `KOSPI`
- `042700` | `Hanmi Semiconductor` | `KOSPI`
- `077500` | `Uniquest` | `KOSPI`
- `092220` | `KEC` | `KOSPI`
- `195870` | `Haeseong DS` | `KOSPI`
- `281820` | `KC Tech` | `KOSPI`
- `402340` | `SK Square` | `KOSPI`

## 3. Metric Correlation Matrix (`q7_correlation_matrix.csv`) & Limitations
- Loaded **4** rows from `q7_correlation_matrix.csv` (`daily_return`, `market_cap_b`, `roe_pct`, `pe_ratio`).
- Separate chronological time-series sector-pair correlation trajectories are not included in the local summary files.
