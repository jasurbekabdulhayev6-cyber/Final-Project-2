# Q3: Yagona Yakuniy Hisobot (Semiconductors — 167 kompaniya)

# Q3: Sektorlararo Korrelyatsiya va Semiconductors (167 kompaniya)

## 1. Asosiy Q3 Natijalari
- **Umumiy juftlik korrelyatsiyasi (CI95):** `0.5669` `[0.5615, 0.5723]`
- **Keskin bozor harakatlari kunlarida korrelyatsiya (CI95, `n_pairs=2628`):** `0.8275` `[0.8236, 0.8314]`
- **Oddiy kunlarda korrelyatsiya (CI95, `n_pairs=2628`):** `0.3266` `[0.3213, 0.3319]`
- **Farq (Keskin - Oddiy):** **`+0.5009`** — keskin harakat kunlarida sektorlar o'rtasidagi bog'liqlik keskin kuchayadi.

## 2. Tanlangan Sektor: Semiconductors and semiconductor equipment
- **`sector_en` bo'yicha aniq soni:** **167** / **4836** (**3.4533%**)
- **Nega 167 va 240?** `167` ta — aniq `sector_en` sektori; `73` ta — faqat `name_en` da `semiconductor` uchraydigan kompaniyalar; jami `240` ta.
- **To'liq ro'yxat fayli:** `q3_semiconductors_167.csv`

### 167 ta Kompaniyaning Bozorlar Bo'yicha Taqsimoti
- `KOSPI`: **167** ta (**100.0%**)

### Dastlabki 15 ta Kompaniya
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

## 3. Ko'rsatkichlar Korrelyatsiyasi va Cheklov
- `q7_correlation_matrix.csv` faylidan **4** qator yuklandi (`daily_return`, `market_cap_b`, `roe_pct`, `pe_ratio`).
- Tayyor lokal fayllarda vaqt o'tishi bilan (`Early` -> `Late`) juftlik korrelyatsiyasining oshgani yoki kamayganini alohida ko'rsatuvchi davriy matritsa berilmagan.


## JSON Summary

```json
{
  "question": "Q3: Did correlations between sectors increase or decrease?",
  "focus_sector": "Semiconductors and semiconductor equipment",
  "sector_en_exact_count": 167,
  "name_en_only_semiconductor_count": 73,
  "all_columns_any_match_count": 240,
  "total_catalog_companies": 4836,
  "focus_sector_share_pct": 3.4533,
  "market_breakdown_within_167": [
    {
      "market": "KOSPI",
      "count": 167,
      "share_within_167_pct": 100.0
    }
  ],
  "q3_report_metrics": {
    "overall_pairwise_corr": 0.5669,
    "overall_ci95": [
      0.5615,
      0.5723
    ],
    "sharp_market_move_days_corr": 0.8275,
    "sharp_ci95": [
      0.8236,
      0.8314
    ],
    "ordinary_days_corr": 0.3266,
    "ordinary_ci95": [
      0.3213,
      0.3319
    ],
    "diff_sharp_minus_ordinary": 0.5009,
    "n_pairs": 2628,
    "raw_q3_lines": [
      "--- Q3: CROSS-SECTOR CORRELATION (SHARP MOVES VS ORDINARY DAYS) ---",
      "Overall pairwise corr (CI95):  0.5669 [0.5615, 0.5723]",
      "Sharp market move days (CI95): 0.8275 [0.8236, 0.8314] (n_pairs=2628)",
      "Ordinary days corr (CI95):     0.3266 [0.3213, 0.3319] (n_pairs=2628)",
      "",
      "[Top 30 Correlated Sector Pairs]",
      "  sector_a   sector_b  correlation",
      "     IT서비스      소프트웨어     0.931497",
      "      전기제품    전자장비와기기     0.925800",
      "      생물공학         제약     0.925006",
      " 건강관리장비와용품         제약     0.924413",
      "디스플레이장비및부품    전자장비와기기     0.923982",
      "   전자장비와기기        핸드셋     0.922778",
      "      전기제품         화학     0.918868",
      " 반도체와반도체장비    전자장비와기기     0.909732"
    ]
  },
  "local_correlation_matrix": [
    {
      "": "daily_return",
      "daily_return": "1.0",
      "market_cap_b": "0.025004037920120997",
      "roe_pct": "-0.005996990232430469",
      "pe_ratio": "-0.01946953801249186"
    },
    {
      "": "market_cap_b",
      "daily_return": "0.025004037920120997",
      "market_cap_b": "1.0",
      "roe_pct": "0.006732897186162835",
      "pe_ratio": "0.008549703029150523"
    },
    {
      "": "roe_pct",
      "daily_return": "-0.005996990232430469",
      "market_cap_b": "0.006732897186162835",
      "roe_pct": "1.0",
      "pe_ratio": "-1.5500462909993192e-05"
    },
    {
      "": "pe_ratio",
      "daily_return": "-0.01946953801249186",
      "market_cap_b": "0.008549703029150523",
      "roe_pct": "-1.5500462909993192e-05",
      "pe_ratio": "1.0"
    }
  ],
  "sample_semiconductors_167": [
    {
      "code_str": "000660",
      "name": "SK하이닉스",
      "name_en": "SK Hynix",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "000990",
      "name": "DB하이텍",
      "name_en": "DB HiTek",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "003160",
      "name": "디아이",
      "name_en": "DI",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "005930",
      "name": "삼성전자",
      "name_en": "Samsung Electronics",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "005935",
      "name": "삼성전자우",
      "name_en": "Samsung Electronics",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "006200",
      "name": "한국전자홀딩스",
      "name_en": "Korea Electronic Holdings",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "011930",
      "name": "신성이엔지",
      "name_en": "Shinsung ENG",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "025560",
      "name": "미래산업",
      "name_en": "future industry",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "029460",
      "name": "케이씨",
      "name_en": "KC",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "042700",
      "name": "한미반도체",
      "name_en": "Hanmi Semiconductor",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "077500",
      "name": "유니퀘스트",
      "name_en": "Uniquest",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "092220",
      "name": "KEC",
      "name_en": "KEC",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "195870",
      "name": "해성디에스",
      "name_en": "Haeseong DS",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "281820",
      "name": "케이씨텍",
      "name_en": "KC Tech",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    },
    {
      "code_str": "402340",
      "name": "SK스퀘어",
      "name_en": "SK Square",
      "sector": "반도체와반도체장비",
      "sector_en": "Semiconductors and semiconductor equipment",
      "market": "KOSPI",
      "market_en": "KOSPI"
    }
  ],
  "methodological_notes": [
    "167 ta kompaniya 'sector_en' ustuni bo'yicha 'Semiconductors and semiconductor equipment' ga aniq kiruvchi ro'yxatdir.",
    "240 ta natija barcha ustunlar bo'yicha 'semiconductor' qidirilganda chiqadi: 167 ta 'sector_en' + 73 ta faqat 'name_en'.",
    "Keskin bozor harakatlari kunlarida (0.8275) korrelyatsiya oddiy kunlardagiga (0.3266) nisbatan +0.5009 ga yuqori; alohida vaqt bo'yicha korrelyatsiya dinamikasi jadvali lokal fayllarda berilmagan."
  ]
}
```
