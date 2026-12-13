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
    q7_dir = os.path.join(_ROOT, "q7_estimate_errors")
    outdir = os.path.join(q7_dir, "outputs")
    if os.path.exists(outdir):
        shutil.rmtree(outdir)
    os.makedirs(outdir, exist_ok=True)

    # build_q7_final.py ni q7_estimate_errors ichiga tartiblash
    src_sc = os.path.join(_ROOT, "build_q7_final.py")
    if os.path.exists(src_sc):
        dst_sc = os.path.join(q7_dir, "build_q7_final.py")
        if os.path.exists(dst_sc):
            os.remove(dst_sc)
        shutil.move(src_sc, dst_sc)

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

    # Wider, cleaner SVG layout (width=1160) with zero text overflow and clear visual structure:
    # Left: Pre-announcement revision timeline (-90d -> -60d -> -30d -> Day 0)
    # Center: Error outcome & directional bias schema (BEAT / IN_LINE / MISS + error_pct)
    # Right: Semiconductors (167) scope & repository status
    chart_name = "q7_summary_chart.svg"
    chart_path = os.path.join(outdir, chart_name)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="475" viewBox="0 0 1160 475">'
        '<rect width="100%" height="100%" fill="#ffffff"/>'
        # Title block
        '<text x="40" y="34" font-size="17" font-weight="bold" fill="#0f172a">'
        'Q7: Earnings Estimate Errors &amp; Pre-Announcement Revisions — Semiconductors (167 Companies)'
        '</text>'
        '<text x="40" y="55" font-size="11.5" fill="#475569">'
        'Pipeline functions: compute_estimate_errors(), sector_estimate_error_summary(), analyze_estimate_revisions() (estimate_lookback_days = 90)'
        '</text>'
        f'<text x="40" y="74" font-size="11.5" fill="#475569">'
        f'Sector: Semiconductors and semiconductor equipment ({len(semi_167)} / {total_companies} = {share_pct}%) | Market: KOSPI 100% (2024-03-27 to 2026-09-02)'
        '</text>'
        '<line x1="40" y1="86" x2="1120" y2="86" stroke="#e2e8f0" stroke-width="1.2"/>'

        # Panel 1 (Left): Pre-Announcement Revisions (-90d to Day 0)
        '<rect x="40" y="102" width="350" height="315" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2" rx="8"/>'
        '<text x="58" y="128" font-size="13" font-weight="bold" fill="#0f172a">1. Pre-Announcement Estimate Revisions</text>'
        '<text x="58" y="147" font-size="10.5" fill="#475569">Tracks consensus (E) drift prior to announcement</text>'
        # Revision trajectory visual inside Panel 1
        '<line x1="65" y1="265" x2="365" y2="265" stroke="#94a3b8" stroke-width="1.2"/>'
        '<line x1="345" y1="168" x2="345" y2="282" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4,3"/>'
        '<text x="345" y="160" font-size="9.5" font-weight="bold" text-anchor="middle" fill="#dc2626">Day 0</text>'
        '<polyline fill="none" stroke="#2563eb" stroke-width="2.4" points="72,248 162,226 252,204 345,186"/>'
        '<polyline fill="none" stroke="#d97706" stroke-width="2.2" stroke-dasharray="5,3" points="72,255 162,262 252,268 345,274"/>'
        '<circle cx="72" cy="248" r="3.5" fill="#2563eb"/>'
        '<circle cx="162" cy="226" r="3.5" fill="#2563eb"/>'
        '<circle cx="252" cy="204" r="3.5" fill="#2563eb"/>'
        '<circle cx="345" cy="186" r="3.5" fill="#2563eb"/>'
        '<text x="72" y="295" font-size="9.5" text-anchor="middle" fill="#334155">-90d</text>'
        '<text x="162" y="295" font-size="9.5" text-anchor="middle" fill="#334155">-60d</text>'
        '<text x="252" y="295" font-size="9.5" text-anchor="middle" fill="#334155">-30d</text>'
        '<text x="345" y="295" font-size="9.5" font-weight="bold" text-anchor="middle" fill="#dc2626">0d</text>'
        '<text x="58" y="322" font-size="10.5" fill="#1e293b">- Config lookback: estimate_lookback_days = 90</text>'
        '<text x="58" y="341" font-size="10.5" fill="#2563eb">- Blue path: upward consensus revision drift</text>'
        '<text x="58" y="360" font-size="10.5" fill="#b45309">- Amber dashed: downward revision drift</text>'
        '<text x="58" y="379" font-size="10.5" fill="#334155">- Connects pre-event revisions to final surprise</text>'
        '<text x="58" y="398" font-size="10.5" fill="#334155">  at announcement in analyze_estimate_revisions()</text>'

        # Panel 2 (Center): Estimate Error & Directional Outcome Structure
        '<rect x="410" y="102" width="350" height="315" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2" rx="8"/>'
        '<text x="428" y="128" font-size="13" font-weight="bold" fill="#0f172a">2. Estimate Error &amp; Directional Bias</text>'
        '<text x="428" y="147" font-size="10.5" fill="#475569">Evaluates actual vs. estimate (E) &amp; one-sided tilt</text>'
        # Horizontal classification bars inside Panel 2
        '<text x="428" y="176" font-size="10.5" font-weight="bold" fill="#15803d">BEAT (actual above estimate threshold)</text>'
        '<rect x="428" y="183" width="240" height="14" fill="#dcfce7" stroke="#16a34a" rx="3"/>'
        '<rect x="428" y="183" width="145" height="14" fill="#16a34a" rx="3"/>'

        '<text x="428" y="218" font-size="10.5" font-weight="bold" fill="#1d4ed8">IN_LINE (error near zero / inline band)</text>'
        '<rect x="428" y="225" width="240" height="14" fill="#dbeafe" stroke="#2563eb" rx="3"/>'
        '<rect x="428" y="225" width="55" height="14" fill="#2563eb" rx="3"/>'

        '<text x="428" y="260" font-size="10.5" font-weight="bold" fill="#b91c1c">MISS (actual below estimate threshold)</text>'
        '<rect x="428" y="267" width="240" height="14" fill="#fee2e2" stroke="#dc2626" rx="3"/>'
        '<rect x="428" y="267" width="110" height="14" fill="#dc2626" rx="3"/>'

        '<text x="428" y="305" font-size="10.5" fill="#1e293b">- Error metrics: error = actual - E, error_pct</text>'
        '<text x="428" y="324" font-size="10.5" fill="#334155">- Summary metrics: beat_rate, miss_rate, inline_rate</text>'
        '<text x="428" y="343" font-size="10.5" fill="#334155">- Tests whether errors lean in one direction</text>'
        '<text x="428" y="362" font-size="10.5" fill="#334155">- Captures error magnitude &amp; cross-firm dispersion</text>'
        '<text x="428" y="381" font-size="10.5" fill="#475569">  (bars depict classification schema, not raw rates)</text>'

        # Panel 3 (Right): Semiconductors Scope & Empirical Data Status
        '<rect x="780" y="102" width="340" height="315" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2" rx="8"/>'
        '<text x="798" y="128" font-size="13" font-weight="bold" fill="#0f172a">3. Semiconductors Scope &amp; Data Status</text>'
        '<text x="798" y="147" font-size="10.5" fill="#475569">Exact sector_en slice &amp; repository availability</text>'
        '<text x="798" y="178" font-size="11" font-weight="bold" fill="#0f172a">Target Sector (167 Companies):</text>'
        '<text x="798" y="198" font-size="10.5" fill="#1e293b">- Semiconductors and semiconductor equipment</text>'
        f'<text x="798" y="218" font-size="10.5" font-weight="bold" fill="#0f172a">- Count: {len(semi_167)} / {total_companies} ({share_pct}% of catalog)</text>'
        '<text x="798" y="238" font-size="10.5" fill="#1e293b">- Exchange: KOSPI = 167 (100.0%)</text>'
        '<text x="798" y="272" font-size="11" font-weight="bold" fill="#b91c1c">Empirical Output Status:</text>'
        '<text x="798" y="292" font-size="10.5" fill="#1e293b">- Functions implemented in earnings_analysis.py</text>'
        '<text x="798" y="312" font-size="10.5" fill="#b91c1c">- No precomputed Q7 CSV table in repository</text>'
        '<text x="798" y="332" font-size="10.5" fill="#334155">- Raw logs show missing/incomplete financial rows</text>'
        '<text x="798" y="352" font-size="10.5" fill="#334155">- Schema ready once parsed E &amp; actual tables load</text>'

        # Footer
        '<text x="40" y="445" font-size="10.5" fill="#64748b">'
        'Sources: Final-Project (src/compute/earnings_analysis.py), all_kompany_information_codes.csv (2024-03-27 to 2026-09-02)'
        '</text>'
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
            "outcome_categories": ["BEAT", "IN_LINE", "MISS"],
            "empirical_output_status": "Analysis functions implemented in src/compute/earnings_analysis.py; no precomputed empirical error/revision CSV table found in repository files.",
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
        "- **Pre-announcement revisions (`analyze_estimate_revisions`, `estimate_lookback_days = 90`):** Tracks how consensus estimates (`E`) shift in the window leading up to announcement dates.\n"
        "- **Error size, dispersion & directional bias (`compute_estimate_errors`, `sector_estimate_error_summary`):** Evaluates actual vs. estimate (`E`) differences (`error`, `error_pct`) across `BEAT`, `IN_LINE`, and `MISS` outcomes (`beat_rate`, `miss_rate`, `inline_rate`) to inspect whether errors lean systematically in one direction.\n"
        "- **Empirical data note:** Functions are implemented in `Final-Project/src/compute/earnings_analysis.py`, while no precomputed empirical error/revision CSV table was present in the inspected repository files.\n\n"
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

    print("Q7 yangilangan grafik va hujjatlar bilan tayyorlandi:", outdir)
    push_to_github("Redraw Q7 SVG chart with wider layout, revision timeline, error breakdown, and 167 Semiconductors scope")


if __name__ == "__main__":
    main()
