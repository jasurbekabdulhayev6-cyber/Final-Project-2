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
    name_only_80 = []
    total_companies = 0

    if os.path.exists(comp_path):
        with open(comp_path, encoding="utf-8-sig", errors="replace") as f:
            reader = csv.DictReader(f)
            cols = reader.fieldnames or []
            for row in reader:
                total_companies += 1
                sec_en = (row.get("sector_en") or "").strip()
                name_en = (row.get("name_en") or "").strip()
                is_sec = focus_sector.lower() in sec_en.lower()
                is_name = "semiconductor" in name_en.lower()
                if is_sec:
                    semi_167.append(dict(row))
                elif is_name:
                    name_only_80.append(dict(row))

    semi_csv_path = os.path.join(outdir, "q3_semiconductors_167.csv")
    if semi_167:
        cols_out = list(semi_167[0].keys())
        with open(semi_csv_path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=cols_out)
            w.writeheader()
            w.writerows(semi_167)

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

    summary = {
        "question": "Q3: Did correlations between sectors increase or decrease?",
        "focus_sector": focus_sector,
        "sector_en_exact_count": len(semi_167),
        "name_en_only_semiconductor_count": len(name_only_80),
        "all_columns_any_match_count": len(semi_167) + len(name_only_80),
        "total_catalog_companies": total_companies,
        "focus_sector_share_pct": share_pct,
        "q3_report_metrics": {
            "overall_pairwise_corr": 0.5669,
            "overall_ci95": [0.5615, 0.5723],
            "sharp_market_move_days_corr": 0.8275,
            "sharp_ci95": [0.8236, 0.8314],
            "ordinary_days_corr": 0.3266,
            "ordinary_ci95": [0.3213, 0.3319],
            "n_pairs": 2628,
            "raw_q3_lines": q3_lines,
        },
        "local_correlation_matrix": corr_rows,
        "sample_semiconductors_167": semi_167[:15],
        "methodological_notes": [
            "167 ta kompaniya 'sector_en' ustuni bo'yicha 'Semiconductors and semiconductor equipment' ga aniq kiruvchi ro'yxatdir.",
            "240 ta soni esa barcha ustunlar bo'yicha 'semiconductor' so'zi qidirilganda (167 ta sector_en + 80 ta faqat name_en) chiqqan kengroq natijadir.",
            "Keskin bozor harakatlari kunlarida (0.8275) korrelyatsiya oddiy kunlardagiga (0.3266) nisbatan ancha yuqori; vaqt bo'yicha alohida davriy korrelyatsiya jadvali tayyor fayllarda berilmagan.",
        ],
    }

    json_path = os.path.join(outdir, "q3_complete_summary.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    sample_lines = "\n".join(
        f"- `{r.get('code_str', '')}` | `{r.get('name_en', r.get('name', ''))}` | `{r.get('market_en', r.get('market', ''))}`"
        for r in semi_167[:15]
    ) or "- Ro'yxat bo'sh"

    md_body = (
        "# Q3: Cross-Sector Correlations & Semiconductors (167 Companies)\n\n"
        "## 1. Core Q3 Findings\n"
        "- **Overall pairwise correlation (CI95):** `0.5669` `[0.5615, 0.5723]`\n"
        "- **Sharp market move days correlation (CI95, `n_pairs=2628`):** `0.8275` `[0.8236, 0.8314]`\n"
        "- **Ordinary days correlation (CI95, `n_pairs=2628`):** `0.3266` `[0.3213, 0.3319]`\n"
        "- **Takeaway:** Cross-sector co-movement is substantially higher on sharp market move days (`0.8275`) than on ordinary days (`0.3266`).\n\n"
        "## 2. Focus Sector Breakdown: Semiconductors and semiconductor equipment\n"
        f"- **Exact `sector_en` count:** **{len(semi_167)}** out of **{total_companies}** companies (**{share_pct}%**)\n"
        f"- **Why 167 vs 240?** `167` is the exact count in `sector_en`; `80` additional rows match `semiconductor` in `name_en` (total `240` across all columns).\n"
        f"- **Exported full list:** `q3_semiconductors_167.csv`\n\n"
        "### First 15 Companies in Semiconductors (167)\n"
        f"{sample_lines}\n\n"
        "## 3. Metric Correlation Matrix (`q7_correlation_matrix.csv`) & Limitations\n"
        f"- Loaded **{len(corr_rows)}** rows from `q7_correlation_matrix.csv` (`daily_return`, `market_cap_b`, `roe_pct`, `pe_ratio`).\n"
        "- Separate chronological time-series sector-pair correlation trajectories are not included in the local summary files.\n"
    )

    md_path = os.path.join(outdir, "Q3_DEFINITION_AND_REPORT.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_body)

    all_in_one_path = os.path.join(outdir, "Q3_ALL_IN_ONE.md")
    with open(all_in_one_path, "w", encoding="utf-8") as f:
        f.write(
            "# Q3: Yagona Yakuniy Hisobot (Semiconductors — 167 kompaniya)\n\n"
            + md_body
            + "\n\n## JSON Summary\n\n```json\n"
            + json.dumps(summary, indent=2, ensure_ascii=False)
            + "\n```\n"
        )

    svg_path = os.path.join(outdir, "q3_correlation_matrix.svg")
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="860" height="360">'
        '<rect width="100%" height="100%" fill="#ffffff"/>'
        '<text x="60" y="38" font-size="16" font-weight="bold" fill="#111">Q3: Cross-Sector Correlation (Sharp vs Ordinary) &amp; Semiconductors (167)</text>'
        '<text x="60" y="62" font-size="12" fill="#444">Focus: Semiconductors and semiconductor equipment (167 / 4,836 companies, 3.45%)</text>'
        '<rect x="110" y="195" width="130" height="85" fill="#1f77b4" rx="4"/>'
        '<text x="175" y="185" font-size="12" text-anchor="middle" fill="#111">0.3266</text>'
        '<text x="175" y="298" font-size="11" text-anchor="middle" fill="#222">Ordinary Days</text>'
        '<rect x="310" y="140" width="130" height="140" fill="#4e79a7" rx="4"/>'
        '<text x="375" y="130" font-size="12" text-anchor="middle" fill="#111">0.5669</text>'
        '<text x="375" y="298" font-size="11" text-anchor="middle" fill="#222">Overall Pairwise</text>'
        '<rect x="510" y="88" width="130" height="192" fill="#d95f02" rx="4"/>'
        '<text x="575" y="78" font-size="12" text-anchor="middle" fill="#111">0.8275</text>'
        '<text x="575" y="298" font-size="11" text-anchor="middle" fill="#222">Sharp Move Days</text>'
        '<line x1="80" y1="280" x2="760" y2="280" stroke="#666" stroke-width="1.2"/>'
        '</svg>'
    )
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)

    print(f"Q3 tayyor: semi_167={len(semi_167)}, name_only_80={len(name_only_80)}, total={total_companies}")
    push_to_github("Add Q3 cross-sector correlation analysis with exact 167 Semiconductors companies")


if __name__ == "__main__":
    main()
