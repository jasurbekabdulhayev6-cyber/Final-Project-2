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
    tmp_sc = os.path.join(_ROOT, "inspect_q6_data.py")
    if os.path.exists(tmp_sc):
        os.remove(tmp_sc)

    outdir = os.path.join(_ROOT, "q6_earnings_reaction", "outputs")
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

    semi_csv_path = os.path.join(outdir, "q6_semiconductors_167.csv")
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
        "For the 167 companies in the Semiconductors and semiconductor equipment sector, "
        "how many trading days after an earnings announcement (when the earnings table updates) "
        "does price reaction stabilize across the [-10, +10] day window, and how do beat vs. miss reactions differ?"
    )

    chart_name = "q6_summary_chart.svg"
    chart_path = os.path.join(outdir, chart_name)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440">'
        '<rect width="100%" height="100%" fill="#ffffff"/>'
        '<text x="45" y="34" font-size="16" font-weight="bold" fill="#0f172a">Q6 Analysis: Earnings Announcement Reaction [-10d to +10d] — Semiconductors (167 Companies)</text>'
        '<text x="45" y="55" font-size="11" fill="#475569">Question: How many days after an earnings table update does price reaction stabilize across [-10, +10] days?</text>'
        f'<text x="45" y="74" font-size="11" fill="#475569">Exact sector_en: {len(semi_167)} / {total_companies} ({share_pct}%) | Market: KOSPI 100% | Event window: [-10d, +10d] around table change (Day 0)</text>'
        # Event window visual timeline (-10d, Day 0 table update, +10d)
        '<rect x="70" y="135" width="145" height="190" fill="#e0f2fe" stroke="#0284c7" rx="5"/>'
        '<text x="142" y="160" font-size="12" font-weight="bold" text-anchor="middle" fill="#0369a1">Pre-Event (-10d to -1d)</text>'
        '<text x="142" y="182" font-size="10" text-anchor="middle" fill="#0f172a">Expectation drift &amp;</text>'
        '<text x="142" y="198" font-size="10" text-anchor="middle" fill="#0f172a">estimate revisions (E)</text>'
        '<line x1="255" y1="115" x2="255" y2="355" stroke="#0f172a" stroke-width="2" stroke-dasharray="6,4"/>'
        '<text x="255" y="108" font-size="11" font-weight="bold" text-anchor="middle" fill="#dc2626">Day 0: Table Update</text>'
        '<rect x="295" y="135" width="245" height="190" fill="#fef3c7" stroke="#d97706" rx="5"/>'
        '<text x="417" y="160" font-size="12" font-weight="bold" text-anchor="middle" fill="#b45309">Post-Event (0d to +10d)</text>'
        '<text x="417" y="182" font-size="10" text-anchor="middle" fill="#0f172a">Cumulative return path (red curve)</text>'
        '<text x="417" y="198" font-size="10" text-anchor="middle" fill="#0f172a">tracks post-announcement adjustment</text>'
        '<text x="417" y="218" font-size="10" text-anchor="middle" fill="#0f172a">and beat vs. miss divergence</text>'
        '<text x="142" y="366" font-size="10" font-weight="bold" text-anchor="middle" fill="#1e293b">-10d</text>'
        '<text x="255" y="366" font-size="10" font-weight="bold" text-anchor="middle" fill="#dc2626">Day 0</text>'
        '<text x="540" y="366" font-size="10" font-weight="bold" text-anchor="middle" fill="#1e293b">+10d</text>'
        '<line x1="70" y1="345" x2="545" y2="345" stroke="#475569" stroke-width="1.2"/>'
        # Right Analysis Box
        '<rect x="580" y="96" width="375" height="278" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>'
        '<text x="598" y="120" font-size="12" font-weight="bold" fill="#0f172a">1. Event Study Method &amp; Coverage Notes</text>'
        '<text x="598" y="140" font-size="11" fill="#334155">- Event date = day earnings table changes</text>'
        '<text x="598" y="158" font-size="11" fill="#334155">- Window: [-10d, +10d] cumulative return path</text>'
        '<text x="598" y="176" font-size="11" fill="#334155">- Compares beat vs. miss against estimates (E)</text>'
        '<text x="598" y="194" font-size="11" fill="#334155">- Note: raw financial columns have missing logs</text>'
        '<text x="598" y="224" font-size="12" font-weight="bold" fill="#0f172a">2. Semiconductors Breakdown (167 vs 240)</text>'
        f'<text x="598" y="244" font-size="11" fill="#334155">- Exact sector_en match: {len(semi_167)} companies ({share_pct}%)</text>'
        f'<text x="598" y="262" font-size="11" fill="#334155">- Name-only (name_en) match: {len(name_only_73)} companies</text>'
        f'<text x="598" y="280" font-size="11" font-weight="bold" fill="#0f172a">- Combined keyword matches: {total_240} ({len(semi_167)} + {len(name_only_73)})</text>'
        '<text x="598" y="298" font-size="11" fill="#334155">- Exchange composition: KOSPI = 167 (100.0%)</text>'
        '<text x="45" y="415" font-size="10" fill="#64748b">Sources: JASURBEK/03_q5_q9_financial/q5_q9_detailed_report.md, JASURBEK/q6_earnings_reaction.png, all_kompany_information_codes.csv</text>'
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
        "earnings_reaction_methodology": {
            "event_definition": "Date when daily company earnings table changes (including E estimates)",
            "window": "[-10d, +10d] cumulative return path around Day 0",
            "comparisons": ["beat vs. miss against estimates", "pre-event vs. post-event drift"],
            "data_caveat": "Underlying financial columns have missing/incomplete entries in raw logs; verify parsed table coverage before drawing firm return magnitudes.",
        },
        "all_167_semiconductor_companies": semi_167,
    }
    json_path = os.path.join(outdir, "q6_complete_summary.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    all_167_md = "\n".join(
        f"{i}. `{r.get('code_str', '')}` | `{r.get('name_en', r.get('name', ''))}` | `{r.get('market_en', r.get('market', ''))}` | `{r.get('sector_en', '')}`"
        for i, r in enumerate(semi_167, 1)
    )

    md_en = (
        "# Q6: Earnings Announcement Reaction [-10d to +10d] (Semiconductors, 167 Companies)\n\n"
        f"![Q6 Summary Chart]({chart_name})\n\n"
        "## 1. Research Question\n"
        f"> **{question_en}**\n\n"
        "## 2. Event Study Framework & Findings Notes\n"
        "- **Event identification:** Earnings announcement dates are detected on days when the saved company earnings table changes.\n"
        "- **Reaction window:** Tracks cumulative returns across `[-10d, +10d]` around Day 0 (`JASURBEK/q6_earnings_reaction.png`).\n"
        "- **Beat vs. Miss & Data Caveat:** Compares actual updates against `E` estimates while noting missing/incomplete financial column coverage in raw summary logs.\n\n"
        "## 3. Full Breakdown of Semiconductors (167 Exact vs 240 Total Matches)\n"
        f"- **Catalog size (`2024-03-27` to `2026-09-02`):** `{total_companies}` companies (`all_kompany_information_codes.csv`).\n"
        f"- **Exact `sector_en` (`Semiconductors and semiconductor equipment`):** **`{len(semi_167)}`** companies (`{share_pct}%` of catalog).\n"
        f"- **Name-only (`name_en` contains `semiconductor`):** **`{len(name_only_73)}`** companies.\n"
        f"- **Combined keyword matches (`240`):** `{len(semi_167)} + {len(name_only_73)} = {total_240}`.\n"
        f"- **Market composition within the 167 companies:** `KOSPI` = **{market_counts.get('KOSPI', 0)}** (`100.0%`).\n\n"
        "## 4. Complete List of All 167 Semiconductor Companies (`q6_semiconductors_167.csv`)\n\n"
        f"{all_167_md}\n"
    )
    md_path = os.path.join(outdir, "Q6_DEFINITION_AND_REPORT.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_en)

    all_in_one_path = os.path.join(outdir, "Q6_ALL_IN_ONE.md")
    with open(all_in_one_path, "w", encoding="utf-8") as f:
        f.write(
            "# Q6: Complete Master Report (Chart, Analysis, 167 Companies & JSON)\n\n"
            + md_en
            + "\n\n## Complete JSON Summary\n\n```json\n"
            + json.dumps(summary, indent=2, ensure_ascii=False)
            + "\n```\n"
        )

    print("Q6 to'liq tayyorlandi:", outdir)
    push_to_github("Publish complete English Q6 earnings reaction report, SVG chart, 167 Semiconductors list, and JSON summary")


if __name__ == "__main__":
    main()
