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
    tmp_sc = os.path.join(_ROOT, "inspect_q7_sources.py")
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

    # Analytical framework diagram for Q7 grounded in earnings_analysis.py functions
    # compute_estimate_errors, sector_estimate_error_summary, analyze_estimate_revisions
    chart_name = "q7_summary_chart.svg"
    chart_path = os.path.join(outdir, chart_name)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1030" height="450">'
        '<rect width="100%" height="100%" fill="#ffffff"/>'
        '<text x="45" y="34" font-size="16" font-weight="bold" fill="#0f172a">Q7: Estimate Errors &amp; Revisions Framework — Semiconductors (167 Companies)</text>'
        '<text x="45" y="54" font-size="11" fill="#475569">Pipeline functions: compute_estimate_errors(), sector_estimate_error_summary(), analyze_estimate_revisions()</text>'
        f'<text x="45" y="72" font-size="11" fill="#475569">Sector: Semiconductors and semiconductor equipment ({len(semi_167)} / {total_companies} = {share_pct}%) | Exchange: KOSPI 100%</text>'
        # Left panel: Error & Outcome Classification Structure
        '<rect x="65" y="102" width="275" height="255" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>'
        '<text x="82" y="126" font-size="12" font-weight="bold" fill="#0f172a">A. Error &amp; Direction Metrics</text>'
        '<text x="82" y="150" font-size="11" fill="#1e293b">- error = actual - estimate (E)</text>'
        '<text x="82" y="170" font-size="11" fill="#1e293b">- error_pct = relative error share</text>'
        '<text x="82" y="196" font-size="11" font-weight="bold" fill="#15803d">- BEAT rate: share above threshold</text>'
        '<text x="82" y="216" font-size="11" font-weight="bold" fill="#b91c1c">- MISS rate: share below threshold</text>'
        '<text x="82" y="236" font-size="11" font-weight="bold" fill="#1d4ed8">- IN_LINE rate: near-zero error share</text>'
        '<text x="82" y="268" font-size="10" fill="#475569">Tests directional bias (one-sided</text>'
        '<text x="82" y="282" font-size="10" fill="#475569">over/under-estimation across events)</text>'
        # Middle panel: Pre-Announcement Revision Trajectory
        '<rect x="360" y="102" width="275" height="255" fill="#eff6ff" stroke="#93c5fd" rx="6"/>'
        '<text x="377" y="126" font-size="12" font-weight="bold" fill="#0f172a">B. Pre-Announcement Revisions</text>'
        '<text x="377" y="150" font-size="11" fill="#1e293b">- Tracks consensus (E) changes in</text>'
        '<text x="377" y="166" font-size="11" fill="#1e293b">  months leading to announcement</text>'
        '<text x="377" y="192" font-size="11" fill="#1e293b">- Lookback window in config:</text>'
        '<text x="377" y="208" font-size="11" font-weight="bold" fill="#1d4ed8">  estimate_lookback_days = 90</text>'
        '<text x="377" y="236" font-size="11" fill="#1e293b">- Evaluates upward vs. downward</text>'
        '<text x="377" y="252" font-size="11" fill="#1e293b">  revision drift before actuals print</text>'
        '<text x="377" y="284" font-size="10" fill="#475569">Links forecast drift prior to Day 0</text>'
        '<text x="377" y="298" font-size="10" fill="#475569">with final surprise at announcement</text>'
        # Right panel: Sector Scope & Data Status
        '<rect x="655" y="102" width="325" height="255" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>'
        '<text x="672" y="126" font-size="12" font-weight="bold" fill="#0f172a">C. Semiconductors Scope (167)</text>'
        '<text x="672" y="150" font-size="11" fill="#334155">- Sector: Semiconductors &amp; equipment</text>'
        f'<text x="672" y="170" font-size="11" font-weight="bold" fill="#0f172a">- Companies: {len(semi_167)} ({share_pct}% of {total_companies})</text>'
        '<text x="672" y="190" font-size="11" fill="#334155">- Market: KOSPI = 167 (100.0%)</text>'
        '<text x="672" y="220" font-size="12" font-weight="bold" fill="#0f172a">D. Empirical Data Caveat</text>'
        '<text x="672" y="242" font-size="11" fill="#b91c1c">- Logic exists in earnings_analysis.py</text>'
        '<text x="672" y="260" font-size="11" fill="#b91c1c">- No precomputed Q7 CSV in repo</text>'
        '<text x="672" y="278" font-size="11" fill="#334155">- Raw logs show missing financial rows</text>'
        '<text x="45" y="420" font-size="10" fill="#64748b">Sources: Final-Project (earnings_analysis.py), all_kompany_information_codes.csv</text>'
        '</svg>'
    )
    with open(chart_path, "w", encoding="utf-8") as f:
        f.write(svg)

    summary = {
        "question_en": question_en,
        "period": "2024-03-27 to 2026-09-02",
        "focus_sector": focus_sector,
        "companies_count": len(semi_167),
        "total_catalog_companies": total_companies,
        "sector_share_pct": share_pct,
        "market_breakdown": dict(market_counts),
        "estimate_error_framework": {
            "lookback_days": 90,
            "functions": [
                "compute_estimate_errors",
                "sector_estimate_error_summary",
                "analyze_estimate_revisions",
            ],
            "metrics": ["error", "error_pct", "beat_rate", "miss_rate", "inline_rate"],
            "empirical_output_status": "Analysis functions defined in src/compute/earnings_analysis.py; no precomputed empirical error/revision CSV table found in repository files.",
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
        "## 2. Analytical Framework & Current Empirical Status\n"
        "- **Error & directional bias (`compute_estimate_errors`, `sector_estimate_error_summary`):** Evaluates actual vs. estimate (`E`) differences (`error`, `error_pct`) and tracks `BEAT`, `MISS`, and `IN_LINE` proportions to check whether errors lean systematically in one direction.\n"
        "- **Pre-announcement revisions (`analyze_estimate_revisions`):** Tracks estimate changes leading up to announcement dates (`estimate_lookback_days = 90`).\n"
        "- **Empirical data note:** Functions are implemented in `Final-Project/src/compute/earnings_analysis.py`, while no precomputed empirical error/revision table was present in the inspected repository files.\n\n"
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
            "# Q7: Complete Master Report (Chart, Framework, 167 Companies & JSON)\n\n"
            + md_en
            + "\n\n## Complete JSON Summary\n\n```json\n"
            + json.dumps(summary, indent=2, ensure_ascii=False)
            + "\n```\n"
        )

    print("Q7 paketi tayyorlandi:", outdir)
    push_to_github("Build Q7 estimate errors and revisions report, SVG chart, 167 Semiconductors list, and JSON summary")


if __name__ == "__main__":
    main()
