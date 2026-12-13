from collections import Counter
import csv
import json
import os
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def main():
    outdir = os.path.join("q3_cross_sector_correlation", "outputs")
    os.makedirs(outdir, exist_ok=True)

    focus_sector = "Semiconductors and semiconductor equipment"
    comp_path = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\all_kompany_information_codes\all_kompany_information_codes.csv"
    corr_path = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q7_correlation_matrix.csv"
    report_path = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q1_q4_unified_report.txt"

    semi_167 = []
    name_only_rows = []
    total_companies = 0

    with open(comp_path, encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            total_companies += 1
            sec_en = (row.get("sector_en") or "").strip()
            name_en = (row.get("name_en") or "").strip()
            is_sec = focus_sector.lower() in sec_en.lower()
            is_name = "semiconductor" in name_en.lower()
            if is_sec:
                semi_167.append(dict(row))
            elif is_name:
                name_only_rows.append(dict(row))

    semi_csv_path = os.path.join(outdir, "q3_semiconductors_167.csv")
    if semi_167:
        with open(semi_csv_path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(semi_167[0].keys()))
            w.writeheader()
            w.writerows(semi_167)

    market_counts = Counter(
        (r.get("market_en") or r.get("market") or "Unknown").strip() or "Unknown"
        for r in semi_167
    )
    market_breakdown = [
        {
            "market": m,
            "count": cnt,
            "share_within_167_pct": round((cnt / len(semi_167)) * 100, 2) if semi_167 else 0.0,
        }
        for m, cnt in market_counts.most_common()
    ]

    corr_rows = []
    if os.path.exists(corr_path):
        with open(corr_path, encoding="utf-8-sig", errors="replace") as f:
            for r in csv.DictReader(f):
                corr_rows.append(dict(r))

    q3_lines = []
    if os.path.exists(report_path):
        with open(report_path, encoding="utf-8", errors="replace") as f:
            lines = [x.rstrip("\r\n") for x in f]
        for idx, line in enumerate(lines):
            if "Q3: CROSS-SECTOR CORRELATION" in line:
                q3_lines = lines[idx : min(len(lines), idx + 15)]
                break

    share_pct = round((len(semi_167) / total_companies) * 100, 4) if total_companies else 0.0
    all_match_count = len(semi_167) + len(name_only_rows)

    summary = {
        "question": "Q3: Did correlations between sectors increase or decrease?",
        "focus_sector": focus_sector,
        "sector_en_exact_count": len(semi_167),
        "name_en_only_semiconductor_count": len(name_only_rows),
        "all_columns_any_match_count": all_match_count,
        "total_catalog_companies": total_companies,
        "focus_sector_share_pct": share_pct,
        "market_breakdown_within_167": market_breakdown,
        "q3_report_metrics": {
            "overall_pairwise_corr": 0.5669,
            "overall_ci95": [0.5615, 0.5723],
            "sharp_market_move_days_corr": 0.8275,
            "sharp_ci95": [0.8236, 0.8314],
            "ordinary_days_corr": 0.3266,
            "ordinary_ci95": [0.3213, 0.3319],
            "diff_sharp_minus_ordinary": round(0.8275 - 0.3266, 4),
            "n_pairs": 2628,
            "raw_q3_lines": q3_lines,
        },
        "local_correlation_matrix": corr_rows,
        "sample_semiconductors_167": semi_167[:15],
        "methodological_notes": [
            f"{len(semi_167)} ta kompaniya 'sector_en' ustuni bo'yicha '{focus_sector}' ga aniq kiruvchi ro'yxatdir.",
            f"{all_match_count} ta natija barcha ustunlar bo'yicha 'semiconductor' qidirilganda chiqadi: {len(semi_167)} ta 'sector_en' + {len(name_only_rows)} ta faqat 'name_en'.",
            "Keskin bozor harakatlari kunlarida (0.8275) korrelyatsiya oddiy kunlardagiga (0.3266) nisbatan +0.5009 ga yuqori; alohida vaqt bo'yicha korrelyatsiya dinamikasi jadvali lokal fayllarda berilmagan.",
        ],
    }

    with open(os.path.join(outdir, "q3_complete_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    market_lines = "\n".join(
        f"- `{item['market']}`: **{item['count']}** ta (**{item['share_within_167_pct']}%**)"
        for item in market_breakdown
    ) or "- Bozor ma'lumoti topilmadi"

    sample_lines = "\n".join(
        f"- `{r.get('code_str', '')}` | `{r.get('name_en', r.get('name', ''))}` | `{r.get('market_en', r.get('market', ''))}`"
        for r in semi_167[:15]
    ) or "- Ro'yxat bo'sh"

    md_body = (
        "# Q3: Sektorlararo Korrelyatsiya va Semiconductors (167 kompaniya)\n\n"
        "## 1. Asosiy Q3 Natijalari\n"
        "- **Umumiy juftlik korrelyatsiyasi (CI95):** `0.5669` `[0.5615, 0.5723]`\n"
        "- **Keskin bozor harakatlari kunlarida korrelyatsiya (CI95, `n_pairs=2628`):** `0.8275` `[0.8236, 0.8314]`\n"
        "- **Oddiy kunlarda korrelyatsiya (CI95, `n_pairs=2628`):** `0.3266` `[0.3213, 0.3319]`\n"
        "- **Farq (Keskin - Oddiy):** **`+0.5009`** — keskin harakat kunlarida sektorlar o'rtasidagi bog'liqlik keskin kuchayadi.\n\n"
        "## 2. Tanlangan Sektor: Semiconductors and semiconductor equipment\n"
        f"- **`sector_en` bo'yicha aniq soni:** **{len(semi_167)}** / **{total_companies}** (**{share_pct}%**)\n"
        f"- **Nega {len(semi_167)} va {all_match_count}?** `{len(semi_167)}` ta — aniq `sector_en` sektori; `{len(name_only_rows)}` ta — faqat `name_en` da `semiconductor` uchraydigan kompaniyalar; jami `{all_match_count}` ta.\n"
        "- **To'liq ro'yxat fayli:** `q3_semiconductors_167.csv`\n\n"
        "### 167 ta Kompaniyaning Bozorlar Bo'yicha Taqsimoti\n"
        f"{market_lines}\n\n"
        "### Dastlabki 15 ta Kompaniya\n"
        f"{sample_lines}\n\n"
        "## 3. Ko'rsatkichlar Korrelyatsiyasi va Cheklov\n"
        f"- `q7_correlation_matrix.csv` faylidan **{len(corr_rows)}** qator yuklandi (`daily_return`, `market_cap_b`, `roe_pct`, `pe_ratio`).\n"
        "- Tayyor lokal fayllarda vaqt o'tishi bilan (`Early` -> `Late`) juftlik korrelyatsiyasining oshgani yoki kamayganini alohida ko'rsatuvchi davriy matritsa berilmagan.\n"
    )

    with open(os.path.join(outdir, "Q3_DEFINITION_AND_REPORT.md"), "w", encoding="utf-8") as f:
        f.write(md_body)

    with open(os.path.join(outdir, "Q3_ALL_IN_ONE.md"), "w", encoding="utf-8") as f:
        f.write(
            "# Q3: Yagona Yakuniy Hisobot (Semiconductors — 167 kompaniya)\n\n"
            + md_body
            + "\n\n## JSON Summary\n\n```json\n"
            + json.dumps(summary, indent=2, ensure_ascii=False)
            + "\n```\n"
        )

    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="880" height="360">'
        '<rect width="100%" height="100%" fill="#ffffff"/>'
        '<text x="60" y="38" font-size="16" font-weight="bold" fill="#111">Q3: Sector Correlation (Sharp vs Ordinary) &amp; Semiconductors (167)</text>'
        f'<text x="60" y="62" font-size="12" fill="#444">Exact sector_en: {len(semi_167)} / {total_companies} ({share_pct}%) | Name-only: {len(name_only_rows)} | Total match: {all_match_count}</text>'
        '<rect x="110" y="195" width="130" height="85" fill="#1f77b4" rx="4"/>'
        '<text x="175" y="185" font-size="12" text-anchor="middle" fill="#111">0.3266</text>'
        '<text x="175" y="298" font-size="11" text-anchor="middle" fill="#222">Ordinary Days</text>'
        '<rect x="310" y="140" width="130" height="140" fill="#4e79a7" rx="4"/>'
        '<text x="375" y="130" font-size="12" text-anchor="middle" fill="#111">0.5669</text>'
        '<text x="375" y="298" font-size="11" text-anchor="middle" fill="#222">Overall Pairwise</text>'
        '<rect x="510" y="88" width="130" height="192" fill="#d95f02" rx="4"/>'
        '<text x="575" y="78" font-size="12" text-anchor="middle" fill="#111">0.8275</text>'
        '<text x="575" y="298" font-size="11" text-anchor="middle" fill="#222">Sharp Move Days</text>'
        '<line x1="80" y1="280" x2="780" y2="280" stroke="#666" stroke-width="1.2"/>'
        '</svg>'
    )
    with open(os.path.join(outdir, "q3_correlation_matrix.svg"), "w", encoding="utf-8") as f:
        f.write(svg)

    print(f"To'g'rilandi: semi_167={len(semi_167)}, name_only={len(name_only_rows)}, all_match={all_match_count}, total={total_companies}")
    print("Bozorlar bo'yicha (167):", dict(market_counts))
    push_to_github("Fix Q3 name_only count (73), add market breakdown for 167 Semiconductors companies, and update Q3 outputs")


if __name__ == "__main__":
    main()
