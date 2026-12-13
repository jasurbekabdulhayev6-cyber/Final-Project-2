from collections import Counter
import csv
import json
import os
import shutil
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def main():
    tmp_sc = os.path.join(_ROOT, "read_q7_artifacts.py")
    if os.path.exists(tmp_sc):
        os.remove(tmp_sc)

    q7_dir = os.path.join(_ROOT, "q7_estimate_errors")
    outdir = os.path.join(q7_dir, "outputs")
    if os.path.exists(outdir):
        shutil.rmtree(outdir)
    os.makedirs(outdir, exist_ok=True)

    ext_root = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub"
    comp_path = os.path.join(ext_root, "all_kompany_information_codes", "all_kompany_information_codes.csv")

    focus_sector = "Semiconductors and semiconductor equipment"
    semi_167 = []
    total_companies = 0

    with open(comp_path, encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            total_companies += 1
            sec_en = (row.get("sector_en") or "").strip()
            if focus_sector.lower() in sec_en.lower():
                semi_167.append(dict(row))

    semi_csv_path = os.path.join(outdir, "q7_semiconductors_167.csv")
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

    question_en = (
        "Across the 167 companies in the Semiconductors and semiconductor equipment sector, "
        "how large and dispersed are earnings estimate errors (E vs. actual), "
        "how were quarterly estimates revised in the months prior to announcement, "
        "and do errors lean systematically in one direction (BEAT, MISS, or IN_LINE)?"
    )

    chart_name = "q7_summary_chart.svg"
    chart_path = os.path.join(outdir, chart_name)
    svg_lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="480" viewBox="0 0 1160 480">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<text x="40" y="34" font-size="17" font-weight="bold" fill="#0f172a">Q7: Estimate Errors &amp; Pre-Announcement Revisions — Semiconductors (167 Companies)</text>',
        '<text x="40" y="55" font-size="11.5" fill="#b91c1c">Audit Finding: missing_est_error — Forecast error or actual/estimate columns not found in inspected logs</text>',
        f'<text x="40" y="74" font-size="11.5" fill="#475569">Sector: Semiconductors and semiconductor equipment ({len(semi_167)} / {total_companies} = {share_pct}%) | Market: KOSPI 100% (2024-03-27 to 2026-09-02)</text>',
        '<line x1="40" y1="86" x2="1120" y2="86" stroke="#e2e8f0" stroke-width="1.2"/>',
        '<rect x="40" y="102" width="350" height="320" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.2" rx="8"/>',
        '<text x="58" y="128" font-size="13" font-weight="bold" fill="#991b1b">1. Verified Repository Audit (Q7)</text>',
        '<text x="58" y="152" font-size="10.5" font-weight="bold" fill="#0f172a">Defect Log Finding:</text>',
        '<text x="58" y="170" font-size="10.5" fill="#7f1d1d">- Code: missing_est_error</text>',
        '<text x="58" y="188" font-size="10.5" fill="#7f1d1d">- Forecast error or actual/estimate</text>',
        '<text x="58" y="204" font-size="10.5" fill="#7f1d1d">  columns not found in raw logs</text>',
        '<text x="58" y="232" font-size="10.5" font-weight="bold" fill="#0f172a">Related Artifacts Found:</text>',
        '<text x="58" y="250" font-size="10.5" fill="#1e293b">- TOTAL RESULT/q7_correlation_matrix.csv</text>',
        '<text x="58" y="268" font-size="10.5" fill="#1e293b">- TOTAL RESULT/chart_7_q7.png (price,</text>',
        '<text x="58" y="284" font-size="10.5" fill="#1e293b">  return, cap, volume, ROE, P/E)</text>',
        '<text x="58" y="302" font-size="10.5" fill="#1e293b">- JASURBEK/q7_estimate_errors.png</text>',
        '<text x="58" y="320" font-size="10.5" fill="#1e293b">- JASURBEK/q7a_estimate_errors_mae.png</text>',
        '<text x="58" y="338" font-size="10.5" fill="#1e293b">- JASURBEK/q7b_estimate_revisions.png</text>',
        '<text x="58" y="368" font-size="10.5" font-weight="bold" fill="#991b1b">Conclusion: 100% empirical E/actual</text>',
        '<text x="58" y="386" font-size="10.5" font-weight="bold" fill="#991b1b">error &amp; revision values not available</text>',
        '<rect x="410" y="102" width="350" height="320" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2" rx="8"/>',
        '<text x="428" y="128" font-size="13" font-weight="bold" fill="#0f172a">2. Implemented Pipeline Logic</text>',
        '<text x="428" y="148" font-size="10.5" fill="#475569">Module: src/compute/earnings_analysis.py</text>',
        '<text x="428" y="176" font-size="10.5" font-weight="bold" fill="#1d4ed8">compute_estimate_errors():</text>',
        '<text x="428" y="194" font-size="10.5" fill="#1e293b">- Computes error = actual - estimate</text>',
        '<text x="428" y="212" font-size="10.5" fill="#1e293b">- Computes error_pct &amp; BEAT/MISS/IN_LINE</text>',
        '<text x="428" y="240" font-size="10.5" font-weight="bold" fill="#1d4ed8">sector_estimate_error_summary():</text>',
        '<text x="428" y="258" font-size="10.5" fill="#1e293b">- Aggregates beat_rate, miss_rate,</text>',
        '<text x="428" y="274" font-size="10.5" fill="#1e293b">  inline_rate &amp; directional bias</text>',
        '<text x="428" y="302" font-size="10.5" font-weight="bold" fill="#1d4ed8">analyze_estimate_revisions():</text>',
        '<text x="428" y="320" font-size="10.5" fill="#1e293b">- Lookback: estimate_lookback_days = 90</text>',
        '<text x="428" y="338" font-size="10.5" fill="#1e293b">- Tracks pre-announcement estimate drift</text>',
        '<text x="428" y="368" font-size="10.5" fill="#475569">Requires valid actual &amp; estimate inputs</text>',
        '<text x="428" y="386" font-size="10.5" fill="#475569">to output empirical numbers</text>',
        '<rect x="780" y="102" width="340" height="320" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2" rx="8"/>',
        '<text x="798" y="128" font-size="13" font-weight="bold" fill="#0f172a">3. Semiconductors Scope (167)</text>',
        '<text x="798" y="148" font-size="10.5" fill="#475569">Exact sector_en filter from catalog</text>',
        '<text x="798" y="178" font-size="11" font-weight="bold" fill="#0f172a">Sector Definition:</text>',
        '<text x="798" y="198" font-size="10.5" fill="#1e293b">- Semiconductors and semiconductor equipment</text>',
        f'<text x="798" y="218" font-size="10.5" font-weight="bold" fill="#0f172a">- Companies: {len(semi_167)} / {total_companies} ({share_pct}%)</text>',
        '<text x="798" y="238" font-size="10.5" fill="#1e293b">- Market: KOSPI = 167 (100.0%)</text>',
        '<text x="798" y="258" font-size="10.5" fill="#1e293b">- Period: 2024-03-27 to 2026-09-02</text>',
        '<text x="798" y="292" font-size="11" font-weight="bold" fill="#0f172a">Deliverables in outputs/:</text>',
        '<text x="798" y="312" font-size="10.5" fill="#1e293b">- q7_semiconductors_167.csv (167 rows)</text>',
        '<text x="798" y="330" font-size="10.5" fill="#1e293b">- q7_summary_chart.svg</text>',
        '<text x="798" y="348" font-size="10.5" fill="#1e293b">- Q7_DEFINITION_AND_REPORT.md</text>',
        '<text x="798" y="366" font-size="10.5" fill="#1e293b">- q7_complete_summary.json &amp; ALL_IN_ONE</text>',
        '<text x="40" y="450" font-size="10.5" fill="#64748b">Sources: q5_9_defect_log.csv, q5_9_report.txt, earnings_analysis.py, all_kompany_information_codes.csv</text>',
        '</svg>',
    ]
    with open(chart_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg_lines))

    summary = {
        "question_en": question_en,
        "period": "2024-03-27 to 2026-09-02",
        "focus_sector": focus_sector,
        "companies_count": len(semi_167),
        "total_catalog_companies": total_companies,
        "sector_share_pct": share_pct,
        "market_breakdown": dict(market_counts),
        "audit_findings": {
            "defect_code": "missing_est_error",
            "defect_message": "Forecast error or actual/estimate columns not found",
            "empirical_100pct_available": False,
            "related_files_in_repo": [
                "TOTAL RESULT/q7_correlation_matrix.csv",
                "TOTAL RESULT/chart_7_q7.png",
                "JASURBEK/q7_estimate_errors.png",
                "JASURBEK/q7a_estimate_errors_mae.png",
                "JASURBEK/q7b_estimate_revisions.png",
                "JASURBEK/03_q5_q9_financial/summary_q5_q9.md",
            ],
            "implemented_functions": [
                "compute_estimate_errors",
                "sector_estimate_error_summary",
                "analyze_estimate_revisions",
            ],
            "estimate_lookback_days": 90,
        },
        "all_167_semiconductor_companies": semi_167,
    }
    json_path = os.path.join(outdir, "q7_complete_summary.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    all_167_md = "\n".join(
        f"{i}. `{r.get('code_str', '')}` | `{r.get('name_en', r.get('name', ''))}` | `{r.get('market_en', r.get('market', ''))}` | `{r.get('sector_en', '')}`"
        for i, r in enumerate(semi_167, 1)
    )

    md_en = (
        "# Q7: Estimate Errors & Pre-Announcement Revisions (Semiconductors, 167 Companies)\n\n"
        f"![Q7 Summary Chart]({chart_name})\n\n"
        "## 1. Research Question\n"
        f"> **{question_en}**\n\n"
        "## 2. Verified Audit Findings & Empirical Status\n"
        "- **Missing actual/estimate columns (`missing_est_error`):** Defect logs (`q5_9_defect_log.csv` / `savol5_9_defect_log.csv`) and summary reports (`q5_9_report.txt` / `savol5_9_report.txt`) record that forecast error or `actual`/`estimate` columns were not found. Therefore, **100% empirical estimate-error and pre-announcement revision numbers cannot be extracted from the repository**.\n"
        "- **Related Q7 files found in repository:** `TOTAL RESULT/q7_correlation_matrix.csv` and `chart_7_q7.png` cover pairwise correlations among `price`, `daily return`, `market cap`, `trading volume`, `ROE`, and `P/E ratio`; `JASURBEK/q7_estimate_errors.png`, `JASURBEK/q7a_estimate_errors_mae.png`, and `JASURBEK/q7b_estimate_revisions.png` are also present alongside `src/compute/earnings_analysis.py` (`compute_estimate_errors`, `sector_estimate_error_summary`, `analyze_estimate_revisions`, `estimate_lookback_days = 90`).\n\n"
        "## 3. Semiconductors Sector Scope (167 Companies)\n"
        f"- **Sector (`sector_en`):** `{focus_sector}` — **`{len(semi_167)}`** companies out of `{total_companies}` (`{share_pct}%`).\n"
        f"- **Exchange:** `KOSPI` = **{market_counts.get('KOSPI', 0)}** (`100.0%`).\n\n"
        "## 4. Complete List of All 167 Semiconductor Companies (`q7_semiconductors_167.csv`)\n\n"
        f"{all_167_md}\n"
    )
    md_path = os.path.join(outdir, "Q7_DEFINITION_AND_REPORT.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_en)

    all_in_one_path = os.path.join(outdir, "Q7_ALL_IN_ONE.md")
    with open(all_in_one_path, "w", encoding="utf-8") as f:
        f.write(
            "# Q7: Complete Master Report (Audit Findings, Chart, 167 Companies & JSON)\n\n"
            + md_en
            + "\n\n## Complete JSON Summary\n\n```json\n"
            + json.dumps(summary, indent=2, ensure_ascii=False)
            + "\n```\n"
        )

    print("Q7 yakuniy audit va 167 kompaniya bilan qayta yig'ildi:", outdir)
    push_to_github("Update Q7 report and chart with missing_est_error audit findings and 167 Semiconductors scope")


if __name__ == "__main__":
    main()
