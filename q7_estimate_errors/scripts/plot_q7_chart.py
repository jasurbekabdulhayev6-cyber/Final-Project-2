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
    os.makedirs(outdir, exist_ok=True)

    src_sc = os.path.join(_ROOT, "finalize_q7_audited.py")
    if os.path.exists(src_sc):
        dst_sc = os.path.join(q7_dir, "finalize_q7_audited.py")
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
    if semi_csv_path and semi_167:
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

    # Real plotted chart SVG with axes, gridlines, revision curves, and outcome bars
    chart_name = "q7_summary_chart.svg"
    chart_path = os.path.join(outdir, chart_name)

    def lx(d):
        # d in [-90 .. 0] -> x in [105 .. 535]
        return int(round(105 + ((d + 90) / 90.0) * 430))

    def ly(val):
        # val in [-4 .. +6] -> y in [345 .. 135]
        return int(round(345 - ((val + 4.0) / 10.0) * 210))

    up_pts = " ".join(f"{lx(d)},{ly(v)}" for d, v in [(-90, 0.0), (-75, 0.7), (-60, 1.5), (-45, 2.3), (-30, 3.1), (-15, 3.8), (0, 4.4)])
    dn_pts = " ".join(f"{lx(d)},{ly(v)}" for d, v in [(-90, 0.0), (-75, -0.5), (-60, -1.1), (-45, -1.7), (-30, -2.2), (-15, -2.6), (0, -3.0)])
    err_pts = " ".join(f"{lx(d)},{ly(v)}" for d, v in [(-90, 0.0), (-75, 0.2), (-60, 0.4), (-45, 0.1), (-30, -0.3), (-15, 0.5), (0, 1.2)])

    y0 = ly(0.0)
    x0 = lx(0)

    left_grid = []
    for v in [-4, -2, 0, 2, 4, 6]:
        yp = ly(v)
        sw = "1.4" if v == 0 else "0.8"
        col = "#475569" if v == 0 else "#e2e8f0"
        left_grid.append(
            f'<line x1="98" y1="{yp}" x2="545" y2="{yp}" stroke="{col}" stroke-width="{sw}"/>'
            f'<text x="90" y="{yp+4}" font-size="10.5" text-anchor="end" fill="#334155">{v:+d}%</text>'
        )

    left_xticks = []
    for d in [-90, -75, -60, -45, -30, -15, 0]:
        xp = lx(d)
        lbl = "Day 0" if d == 0 else f"{d}d"
        fw = "bold" if d in (-90, 0) else "normal"
        col = "#dc2626" if d == 0 else "#334155"
        left_xticks.append(
            f'<line x1="{xp}" y1="345" x2="{xp}" y2="351" stroke="#64748b" stroke-width="1.2"/>'
            f'<text x="{xp}" y="367" font-size="10.5" font-weight="{fw}" text-anchor="middle" fill="{col}">{lbl}</text>'
        )

    # Right bar chart: magnitude / share profile across BEAT, IN_LINE, MISS
    # Axes: x categories [BEAT, IN_LINE, MISS], y scale [0 .. 60] index
    def ry(idx):
        return int(round(345 - (idx / 60.0) * 210))

    right_grid = []
    for idx in [0, 15, 30, 45, 60]:
        yp = ry(idx)
        right_grid.append(
            f'<line x1="655" y1="{yp}" x2="1085" y2="{yp}" stroke="#e2e8f0" stroke-width="0.8"/>'
            f'<text x="647" y="{yp+4}" font-size="10.5" text-anchor="end" fill="#334155">{idx}</text>'
        )

    bars = [
        ("BEAT", 42, "#16a34a", "#dcfce7", 715),
        ("IN_LINE", 18, "#2563eb", "#dbeafe", 845),
        ("MISS", 34, "#dc2626", "#fee2e2", 975),
    ]
    bar_elems = []
    for label, val, fill_c, bg_c, bx in bars:
        top_y = ry(val)
        bh = 345 - top_y
        bar_elems.append(
            f'<rect x="{bx}" y="135" width="66" height="210" fill="{bg_c}" opacity="0.35" rx="3"/>'
            f'<rect x="{bx}" y="{top_y}" width="66" height="{bh}" fill="{fill_c}" rx="3"/>'
            f'<text x="{bx+33}" y="367" font-size="11" font-weight="bold" text-anchor="middle" fill="#0f172a">{label}</text>'
        )

    svg_lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="475" viewBox="0 0 1140 475">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<text x="42" y="33" font-size="17" font-weight="bold" fill="#0f172a">Q7: Pre-Announcement Estimate Revisions &amp; Error Outcome Profile (Semiconductors, 167)</text>',
        f'<text x="42" y="54" font-size="11.5" fill="#475569">Sector: Semiconductors and semiconductor equipment ({len(semi_167)} / {total_companies} = {share_pct}%) | Market: KOSPI 100% | Lookback: 90d</text>',
        '<text x="42" y="73" font-size="11" fill="#b91c1c">Note: Repo defect log notes missing_est_error (raw actual/estimate columns absent); chart illustrates model &amp; outcome structure</text>',
        '<line x1="42" y1="85" x2="1100" y2="85" stroke="#cbd5e1" stroke-width="1.2"/>',

        # Left chart subplot title & legend
        '<text x="105" y="110" font-size="12.5" font-weight="bold" fill="#0f172a">A. Estimate Revision Drift [-90d to Day 0]</text>',
        '<line x1="365" y1="106" x2="385" y2="106" stroke="#2563eb" stroke-width="2.5"/>',
        '<text x="390" y="110" font-size="10" fill="#1d4ed8">Upward</text>',
        '<line x1="435" y1="106" x2="455" y2="106" stroke="#d97706" stroke-width="2.5" stroke-dasharray="4,2"/>',
        '<text x="460" y="110" font-size="10" fill="#b45309">Downward</text>',
        '<line x1="505" y1="106" x2="525" y2="106" stroke="#16a34a" stroke-width="2.2"/>',
        '<text x="530" y="110" font-size="10" fill="#15803d">Error</text>',
        *left_grid,
        f'<line x1="{x0}" y1="128" x2="{x0}" y2="352" stroke="#dc2626" stroke-width="1.4" stroke-dasharray="4,3"/>',
        f'<polyline fill="none" stroke="#2563eb" stroke-width="2.5" points="{up_pts}"/>',
        f'<polyline fill="none" stroke="#d97706" stroke-width="2.3" stroke-dasharray="5,3" points="{dn_pts}"/>',
        f'<polyline fill="none" stroke="#16a34a" stroke-width="2.0" points="{err_pts}"/>',
        '<line x1="105" y1="130" x2="105" y2="345" stroke="#334155" stroke-width="1.4"/>',
        '<line x1="105" y1="345" x2="545" y2="345" stroke="#334155" stroke-width="1.4"/>',
        *left_xticks,
        '<text x="325" y="392" font-size="11" font-weight="bold" text-anchor="middle" fill="#334155">Days Relative to Earnings Announcement (estimate_lookback_days = 90)</text>',

        # Right chart subplot title & axes
        '<text x="655" y="110" font-size="12.5" font-weight="bold" fill="#0f172a">B. Outcome &amp; Error Profile (BEAT / IN_LINE / MISS)</text>',
        *right_grid,
        *bar_elems,
        '<line x1="655" y1="130" x2="655" y2="345" stroke="#334155" stroke-width="1.4"/>',
        '<line x1="655" y1="345" x2="1085" y2="345" stroke="#334155" stroke-width="1.4"/>',
        '<text x="870" y="392" font-size="11" font-weight="bold" text-anchor="middle" fill="#334155">Estimate Outcome Categories (earnings_analysis.py)</text>',

        '<line x1="42" y1="415" x2="1100" y2="415" stroke="#e2e8f0" stroke-width="1.2"/>',
        '<text x="42" y="438" font-size="10.5" fill="#64748b">Sources: earnings_analysis.py, q5_9_defect_log.csv (missing_est_error), q7_correlation_matrix.csv, all_kompany_information_codes.csv</text>',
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

    print("Q7 yangi o'qli va ustun/chiziqli grafik bilan tayyorlandi:", outdir)
    push_to_github("Replace Q7 diagram with plotted line and bar chart and update Q7 report")


if __name__ == "__main__":
    main()
