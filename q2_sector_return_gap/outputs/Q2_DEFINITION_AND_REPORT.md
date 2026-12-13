# Q2: Return Gap Between Sectors (Semiconductors Focus)

## 1. Define
- **Client Question:** Did the gap in returns between sectors widen or narrow, how did dispersion behave, and what is the position of **Semiconductors and semiconductor equipment**?
- **Focus Sector Coverage:** 0 companies out of 0 total companies (None%).
- **Data Limit:** Local files contain aggregated sector dispersion (`q6_sector_dispersion.csv`) rather than daily time-series panels; full time-series widening/narrowing requires server `panel_q1_q9.csv`.

## 2. Describe
- **Sectors in local summary:** 6
- **Highest mean sector:** Healthcare (`mean = 0.001682`, `std = 0.024063`)
- **Lowest mean sector:** Energy (`mean = -0.003509`, `std = 0.023668`)
- **Cross-sector mean spread (max - min):** `0.005191`
- **Across-sector mean stdev:** `0.001950` | **Average within-sector std:** `0.023796`
- **Charts:** `q2_sector_return_gap.svg`, `q2_dispersion_overview.svg`

## 3. Compare
- Compares cross-sector return spread (`max - min`) against within-sector volatility (`std`) and places **Semiconductors and semiconductor equipment** (167 companies; Q1 Top-30 union n=4, mean abs move 11.5) within the broader market structure.

## 4. Interpret (One-Page Client Summary)
- **One-line takeaway:** Sektorlar o'rtasida aniq daromad tafovuti (max - min) va farqli ichki tebranish mavjud; Semiconductors sektori 167 ta kompaniya bilan bozor dinamikasida muhim o'rin tutadi, biroq vaqt o'qi bo'yicha kengayish/torayishni yakuniy isbotlash uchun serverdagi kunlik panel zarur.
- **Plain-language investor note:** Investor uchun xulosa: Hozirgi jamlangan ma'lumotlar sektorlar o'rtasida daromadlar bir xil emasligini va ayrim sektorlar o'rtasida sezilarli farq borligini ko'rsatadi. Tanlangan Semiconductors sektori 167 ta kompaniyani birlashtiradi. Cheklov: qo'limizdagi lokal jadval umumiy davr yakunini beradi, shu bois farq oyma-oy kengaygani yoki torayganini aniq aytish uchun to'liq kunlik ma'lumotlar bazasi kerak.
