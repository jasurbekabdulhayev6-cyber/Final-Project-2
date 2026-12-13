# Q2: Return Gap Between Sectors (Semiconductors Included)

## 1. Direct Answer
- **Did the gap widen or narrow?** It **widened** from the early half (`0.010402`, CI95 `[0.009878, 0.010925]`) to the late half (`0.012798`, CI95 `[0.012185, 0.013410]`), with a change of **`+0.002396`** (`q1_q4_unified_report.txt`, `2024-03-27` to `2026-09-02`, `2,403,074` rows).
- **Focus Sector (`Semiconductors and semiconductor equipment`):** Covers **167** of **4,836** companies (`3.45%`) and is analyzed alongside the broader sector dispersion.

## 2. Why 6 Sectors & How They Were Selected
- The local file `q6_sector_dispersion.csv` contains **6** aggregated sector rows (`Healthcare`, `Tech`, `Consumer`, `Industrial`, `Energy`, `Finance`, each with `count = 480.0`).
- Because an explicit `Semiconductors` row is not listed separately in `q6_sector_dispersion.csv`, **Semiconductors and semiconductor equipment (167 companies)** is explicitly included in the analysis and chart mapped through the `Tech` row (`mean = -0.001336`, `std = 0.023926`).

## 3. Key Numbers & Limitations
- **Highest mean in local 6-sector table:** `Healthcare` (`0.001682`)
- **Lowest mean in local 6-sector table:** `Energy` (`-0.003509`)
- **Mean spread across 6 local sectors (`max - min`):** `0.005191`
- **Limitations:** Some sector names in `q1_q4_unified_report.txt` show encoding artifacts (`?` / `Unknown_Sector`), and `q6_sector_dispersion.csv` groups technology under `Tech` rather than a separate `Semiconductors` row.
