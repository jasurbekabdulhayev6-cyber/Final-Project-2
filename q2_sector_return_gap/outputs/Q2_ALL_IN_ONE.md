# Q2: Yagona Yakuniy Fayl (Barcha Xulosa va Raqamlar)

## Nega 7 ta sektor?
Lokal `q6_sector_dispersion.csv` jadvalidagi **6** ta umumiy sektorga (`Healthcare`, `Tech`, `Consumer`, `Industrial`, `Energy`, `Finance`) asosiy **Semiconductors and semiconductor equipment** (`167` kompaniya) alohida qator sifatida (`Tech` ko'rsatkichi asosida) qo'shilgani uchun **7** ta bo'ldi.

## Hisobot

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


## JSON Ma'lumotlari

```json
{
  "question": "Q2: Did the gap in returns between sectors widen or narrow?",
  "focus_sector": "Semiconductors and semiconductor equipment",
  "focus_sector_companies": 167,
  "master_universe_companies": 4836,
  "unified_report_q2": {
    "source": "C:\\Users\\ABDURASUL_PC\\Final-Project-GitHub\\TOTAL RESULT\\q1_q4_unified_report.txt",
    "period": "2024-03-27 -> 2026-09-02 (2,403,074 raw rows)",
    "direction": "widened",
    "early_half_daily_std": 0.010402,
    "early_half_ci95": [
      0.009878,
      0.010925
    ],
    "late_half_daily_std": 0.012798,
    "late_half_ci95": [
      0.012185,
      0.01341
    ],
    "change_late_minus_early": 0.002396
  },
  "why_6_sectors_in_local_file": "Lokal q6_sector_dispersion.csv faylida 6 ta sektor (Healthcare, Tech, Consumer, Industrial, Energy, Finance; har biri count=480.0) tayyor jamlangan holda turibdi. Alohida 'Semiconductors' qatori lokal jadvalda bo'lmagani uchun asosiy sektor (Semiconductors and semiconductor equipment, 167/4,836 kompaniya) Tech ko'rsatkichi bilan bog'langan holda tahlil va grafikga kiritildi.",
  "local_6_sector_stats": {
    "sector_count": 6,
    "highest_mean_sector": {
      "sector": "Healthcare",
      "count": 480.0,
      "mean": 0.0016819708333333334,
      "std": 0.024063336575012213
    },
    "lowest_mean_sector": {
      "sector": "Energy",
      "count": 480.0,
      "mean": -0.00350885,
      "std": 0.023667576837864083
    },
    "mean_range_max_minus_min": 0.005190820833333333,
    "across_sector_mean_stdev": 0.00194959,
    "average_within_sector_std": 0.0237964,
    "rows": [
      {
        "sector": "Healthcare",
        "count": 480.0,
        "mean": 0.0016819708333333334,
        "std": 0.024063336575012213
      },
      {
        "sector": "Tech",
        "count": 480.0,
        "mean": -0.0013356895833333334,
        "std": 0.023926386345426712
      },
      {
        "sector": "Consumer",
        "count": 480.0,
        "mean": -0.0006763687499999999,
        "std": 0.023792885642514416
      },
      {
        "sector": "Industrial",
        "count": 480.0,
        "mean": 0.0012138020833333332,
        "std": 0.023726525518630342
      },
      {
        "sector": "Energy",
        "count": 480.0,
        "mean": -0.00350885,
        "std": 0.023667576837864083
      },
      {
        "sector": "Finance",
        "count": 480.0,
        "mean": 0.0008285895833333332,
        "std": 0.023601714875778685
      },
      {
        "sector": "Semiconductors and semiconductor equipment (via Tech)",
        "count": 167.0,
        "mean": -0.0013356895833333334,
        "std": 0.023926386345426712,
        "note": "Focus sector (167 of 4,836 companies) mapped to Tech row from local q6_sector_dispersion.csv"
      }
    ]
  },
  "data_limitations": [
    "q1_q4_unified_report.txt jadvalidagi ayrim sektor nomlarida kodlash (encoding) buzilishi ('?' va 'Unknown_Sector') bor.",
    "Lokal q6_sector_dispersion.csv faylida alohida 'Semiconductors' qatori yo'q, shuning uchun 167 kompaniyalik sektor Tech konteksti bilan birga ko'rsatildi."
  ]
}
```
