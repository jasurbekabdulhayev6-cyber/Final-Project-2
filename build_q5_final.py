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
    tmp_sc = os.path.join(_ROOT, "read_q5_results.py")
    if os.path.exists(tmp_sc):
        os.remove(tmp_sc)

    outdir = os.path.join(_ROOT, "q5_operating_margin_return", "outputs")
    os.makedirs(outdir, exist_ok=True)

    ext_root = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub"
    comp_path = os.path.join(ext_root, "all_kompany_information_codes", "all_kompany_information_codes.csv")

    focus_sector = "Semiconductors and semiconductor equipment"
    semi_167 = []
    name_only_73 = []
    total_companies = 0

    with open(comp_path, encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            total_companies += 1
            sec_en = (row.get("sector_en") or "").strip()
            name_en = (row.get("name_en") or "").strip()
            if focus_sector.lower() in sec_en.lower():
                semi_167.append(dict(row))
            elif "semiconductor" in name_en.lower():
                name_only_73.append(dict(row))

    semi_csv_path = os.path.join(outdir, "q5_semiconductors_167.csv")
    if semi_167:
        with open(semi_csv_path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(semi_167[0].keys()))
            w.writeheader()
            w.writerows(semi_167)

    market_counts = Counter(
        (r.get("market_en") or r.get("market") or "Unknown").strip() or "Unknown"
        for r in semi_167
    )
    share_pct = round((len(semi_167) / total_companies) * 100, 4) if total_companies else 0.0
    total_240 = len(semi_167) + len(name_only_73)

    question_en = (
        "Within the Semiconductors and semiconductor equipment sector (167 companies), "
        "do higher operating margins align with higher stock returns, and do margin improvers outperform high-initial-margin peers?"
    )

    chart_name = "q5_summary_chart.svg"
    chart_path = os.path.join(outdir, chart_name)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440">'
        '<rect width="100%" height="100%" fill="#ffffff"/>'
        '<text x="45" y="34" font-size="16" font-weight="bold" fill="#0f172a">Q5 Analysis: Operating Margin vs Stock Returns — Semiconductors (167 Companies)</text>'
        '<text x="45" y="55" font-size="11" fill="#475569">Question: Do higher operating margins align with higher stock returns, and how do margin improvers compare?</text>'
        f'<text x="45" y="74" font-size="11" fill="#475569">Exact sector_en: {len(semi_167)} / {total_companies} ({share_pct}%) | Market: KOSPI 100% | Sector corr: 0.5652 | Within-sector mean: 0.1727</text>'
        # Cross-sector vs within-sector correlation bars
        '<rect x="75" y="135" width="95" height="200" fill="#2563eb" rx="4"/>'
        '<text x="122" y="125" font-size="12" font-weight="bold" text-anchor="middle" fill="#0f172a">0.5652</text>'
        '<text x="122" y="352" font-size="10" font-weight="bold" text-anchor="middle" fill="#1e293b">Sector Corr</text>'
        '<text x="122" y="366" font-size="9" text-anchor="middle" fill="#64748b">(Margin vs Ret)</text>'
        '<rect x="182" y="274" width="95" height="61" fill="#0ea5e9" rx="4"/>'
        '<text x="229" y="264" font-size="12" font-weight="bold" text-anchor="middle" fill="#0f172a">0.1727</text>'
        '<text x="229" y="352" font-size="10" font-weight="bold" text-anchor="middle" fill="#1e293b">Within-Sector</text>'
        '<text x="229" y="366" font-size="9" text-anchor="middle" fill="#64748b">(Mean Corr)</text>'
        # Margin improvers vs high-initial-margin comparison
        '<rect x="325" y="245" width="95" height="90" fill="#16a34a" rx="4"/>'
        '<text x="372" y="235" font-size="12" font-weight="bold" text-anchor="middle" fill="#0f172a">+0.87%</text>'
        '<text x="372" y="352" font-size="10" font-weight="bold" text-anchor="middle" fill="#1e293b">Improvers</text>'
        '<text x="372" y="366" font-size="9" text-anchor="middle" fill="#64748b">(Margin gain)</text>'
        '<rect x="432" y="335" width="95" height="45" fill="#dc2626" rx="4"/>'
        '<text x="479" y="395" font-size="12" font-weight="bold" text-anchor="middle" fill="#0f172a">-1.25%</text>'
        '<text x="479" y="352" font-size="10" font-weight="bold" text-anchor="middle" fill="#1e293b">High Initial</text>'
        '<text x="479" y="366" font-size="9" text-anchor="middle" fill="#64748b">(Margin level)</text>'
        '<line x1="55" y1="335" x2="555" y2="335" stroke="#475569" stroke-width="1.2"/>'
        # Right Analysis Box
        '<rect x="580" y="96" width="375" height="278" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>'
        '<text x="598" y="120" font-size="12" font-weight="bold" fill="#0f172a">1. Key Operating Margin Findings</text>'
        '<text x="598" y="140" font-size="11" fill="#334155">- Sector correlation (margin vs return): 0.5652</text>'
        '<text x="598" y="158" font-size="11" fill="#334155">- Within-sector correlation mean: 0.1727</text>'
        '<text x="598" y="176" font-size="11" fill="#334155">- Margin improvers vs high initial: +0.87% vs -1.25%</text>'
        '<text x="598" y="194" font-size="11" fill="#334155">- Median return reduces single-outlier distortion</text>'
        '<text x="598" y="224" font-size="12" font-weight="bold" fill="#0f172a">2. Semiconductors Breakdown (167 vs 240)</text>'
        f'<text x="598" y="244" font-size="11" fill="#334155">- Exact sector_en match: {len(semi_167)} companies ({share_pct}%)</text>'
        f'<text x="598" y="262" font-size="11" fill="#334155">- Name-only (name_en) match: {len(name_only_73)} companies</text>'
        f'<text x="598" y="280" font-size="11" font-weight="bold" fill="#0f172a">- Combined keyword matches: {total_240} ({len(semi_167)} + {len(name_only_73)})</text>'
        '<text x="598" y="298" font-size="11" fill="#334155">- Exchange composition: KOSPI = 167 (100.0%)</text>'
        '<text x="45" y="415" font-size="10" fill="#64748b">Sources: JASURBEK/03_q5_q9_financial/q5_q9_detailed_report.md, all_kompany_information_codes.csv</text>'
        '</svg>'
    )
    with open(chart_path, "w", encoding="utf-8") as f:
        f.write(svg)

    summary = {
        "question_en": question_en,
        "period": "2024-03-27 to 2026-09-02",
        "focus_sector": focus_sector,
        "sector_en_exact_count": len(semi_167),
        "name_en_only_count": len(name_only_73),
        "total_keyword_matches_240": total_240,
        "total_catalog_companies": total_companies,
        "focus_sector_share_pct": share_pct,
        "market_breakdown_167": dict(market_counts),
        "operating_margin_findings": {
            "sector_correlation_margin_vs_median_cum_return": 0.5652,
            "within_sector_correlation_mean": 0.1727,
            "margin_improvers_vs_high_initial_margin_pct": {"improvers": 0.87, "high_initial": -1.25},
        },
        "all_167_semiconductor_companies": semi_167,
    }
    json_path = os.path.join(outdir, "q5_complete_summary.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    all_167_md = "\n".join(
        f"{i}. `{r.get('code_str', '')}` | `{r.get('name_en', r.get('name', ''))}` | `{r.get('market_en', r.get('market', ''))}` | `{r.get('sector_en', '')}`"
        for i, r in enumerate(semi_167, 1)
    )

    md_en = (
        "# Q5: Operating Margin vs. Stock Returns (Semiconductors, 167 Companies)\n\n"
        f"![Q5 Summary Chart]({chart_name})\n\n"
        "## 1. Research Question\n"
        f"> **{question_en}**\n\n"
        "## 2. Empirical Findings & Answer\n"
        "- **Sector correlation (mean operating margin vs. median cumulative return):** `0.5652`.\n"
        "- **Within-sector correlation mean:** `0.1727`.\n"
        "- **Margin improvers vs. high initial margin:** `0.87%` vs. `-1.25%` (using median stock return to reduce single-outlier distortion).\n\n"
        "## 3. Full Breakdown of Semiconductors (167 Exact vs 240 Total Matches)\n"
        f"- **Catalog size (`2024-03-27` to `2026-09-02`):** `{total_companies}` companies (`all_kompany_information_codes.csv`).\n"
        f"- **Exact `sector_en` (`Semiconductors and semiconductor equipment`):** **`{len(semi_167)}`** companies (`{share_pct}%` of catalog).\n"
        f"- **Name-only (`name_en` contains `semiconductor`):** **`{len(name_only_73)}`** companies.\n"
        f"- **Combined keyword matches (`240`):** `{len(semi_167)} + {len(name_only_73)} = {total_240}`.\n"
        f"- **Market composition within the 167 companies:** `KOSPI` = **{market_counts.get('KOSPI', 0)}** (`100.0%`).\n\n"
        "## 4. Complete List of All 167 Semiconductor Companies (`q5_semiconductors_167.csv`)\n\n"
        f"{all_167_md}\n"
    )
    md_path = os.path.join(outdir, "Q5_DEFINITION_AND_REPORT.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_en)

    all_in_one_path = os.path.join(outdir, "Q5_ALL_IN_ONE.md")
    with open(all_in_one_path, "w", encoding="utf-8") as f:
        f.write(
            "# Q5: Complete Master Report (Chart, Analysis, 167 Companies & JSON)\n\n"
            + md_en
            + "\n\n## Complete JSON Summary\n\n```json\n"
            + json.dumps(summary, indent=2, ensure_ascii=False)
            + "\n```\n"
        )

    print("Q5 to'liq tayyorlandi:", outdir)
    push_to_github("Publish complete English Q5 operating margin report, SVG chart, 167 Semiconductors list, and JSON summary")


if __name__ == "__main__":
    main()
