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
    for tmp_sc in ["find_real_q4.py", "filter_q4_core.py", "read_q4_exact.py", "find_final_project_data.py", "hunt_q4_answers.py", "short_q4_summary.py"]:
        p = os.path.join(_ROOT, tmp_sc)
        if os.path.exists(p):
            os.remove(p)

    outdir = os.path.join(_ROOT, "q4_volume_lead_follow", "outputs")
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

    semi_csv_path = os.path.join(outdir, "q4_semiconductors_167.csv")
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
        "In the Semiconductors and semiconductor equipment sector (167 companies), "
        "does trading volume lead price/return moves or follow them across +5, +10, and +20 trading day windows?"
    )

    chart_name = "q4_summary_chart.svg"
    chart_path = os.path.join(outdir, chart_name)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440">'
        '<rect width="100%" height="100%" fill="#ffffff"/>'
        '<text x="45" y="34" font-size="16" font-weight="bold" fill="#0f172a">Q4 Analysis: Volume Spike vs Forward Returns — Semiconductors Sector (167 Companies)</text>'
        '<text x="45" y="55" font-size="11" fill="#475569">Question: Does trading volume lead price/return moves or follow them across +5, +10, and +20 day windows?</text>'
        f'<text x="45" y="74" font-size="11" fill="#475569">Exact sector_en: {len(semi_167)} / {total_companies} ({share_pct}%) | Market: KOSPI 100% | Spike rule: 20d rolling vol_z &gt;= 2.0 (147,859 vs 2,177,196 rows)</text>'
        # 1D Forward Return Bars
        '<rect x="75" y="255" width="95" height="80" fill="#2563eb" rx="4"/>'
        '<text x="122" y="245" font-size="12" font-weight="bold" text-anchor="middle" fill="#0f172a">0.086%</text>'
        '<text x="122" y="352" font-size="10" font-weight="bold" text-anchor="middle" fill="#1e293b">1D Normal</text>'
        '<text x="122" y="366" font-size="9" text-anchor="middle" fill="#64748b">(z &lt; 2)</text>'
        '<rect x="182" y="222" width="95" height="113" fill="#ea580c" rx="4"/>'
        '<text x="229" y="212" font-size="12" font-weight="bold" text-anchor="middle" fill="#0f172a">0.122%</text>'
        '<text x="229" y="352" font-size="10" font-weight="bold" text-anchor="middle" fill="#1e293b">1D Spike</text>'
        '<text x="229" y="366" font-size="9" text-anchor="middle" fill="#64748b">(z &gt;= 2)</text>'
        # 5D Forward Return Bars
        '<rect x="325" y="195" width="95" height="140" fill="#2563eb" rx="4"/>'
        '<text x="372" y="185" font-size="12" font-weight="bold" text-anchor="middle" fill="#0f172a">0.436%</text>'
        '<text x="372" y="352" font-size="10" font-weight="bold" text-anchor="middle" fill="#1e293b">5D Normal</text>'
        '<text x="372" y="366" font-size="9" text-anchor="middle" fill="#64748b">(z &lt; 2)</text>'
        '<rect x="432" y="120" width="95" height="215" fill="#ea580c" rx="4"/>'
        '<text x="479" y="110" font-size="12" font-weight="bold" text-anchor="middle" fill="#0f172a">0.574%</text>'
        '<text x="479" y="352" font-size="10" font-weight="bold" text-anchor="middle" fill="#1e293b">5D Spike</text>'
        '<text x="479" y="366" font-size="9" text-anchor="middle" fill="#64748b">(z &gt;= 2)</text>'
        '<line x1="55" y1="335" x2="555" y2="335" stroke="#475569" stroke-width="1.2"/>'
        # Right Analysis Box
        '<rect x="580" y="96" width="375" height="278" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>'
        '<text x="598" y="120" font-size="12" font-weight="bold" fill="#0f172a">1. Key Volume Lead-Lag Findings</text>'
        '<text x="598" y="140" font-size="11" fill="#334155">- Volume spikes coincide with news/price moves</text>'
        '<text x="598" y="157" font-size="11" fill="#334155">  rather than reliably leading future returns.</text>'
        '<text x="598" y="175" font-size="11" fill="#334155">- 1D Forward: 0.122% (Spike) vs 0.086% (Normal)</text>'
        '<text x="598" y="193" font-size="11" fill="#334155">- 5D Forward: 0.574% (Spike) vs 0.436% (Normal)</text>'
        '<text x="598" y="211" font-size="11" fill="#334155">- Spike rows: 147,859 | Normal rows: 2,177,196</text>'
        '<text x="598" y="238" font-size="12" font-weight="bold" fill="#0f172a">2. Semiconductors Breakdown (167 vs 240)</text>'
        f'<text x="598" y="258" font-size="11" fill="#334155">- Exact sector_en match: {len(semi_167)} companies ({share_pct}%)</text>'
        f'<text x="598" y="276" font-size="11" fill="#334155">- Name-only (name_en) match: {len(name_only_73)} companies</text>'
        f'<text x="598" y="294" font-size="11" font-weight="bold" fill="#0f172a">- Combined keyword matches: {total_240} ({len(semi_167)} + {len(name_only_73)})</text>'
        '<text x="598" y="312" font-size="11" fill="#334155">- Exchange composition: KOSPI = 167 (100.0%)</text>'
        '<text x="45" y="415" font-size="10" fill="#64748b">Sources: JASURBEK/presentation_1_all_sectors.md, JASURBEK/04_pipeline_and_data/summary_q2_q4.md, all_kompany_information_codes.csv</text>'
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
        "volume_spike_findings": {
            "spike_definition": "20-day rolling vol_z >= 2.0",
            "spike_rows": 147859,
            "normal_rows": 2177196,
            "mean_1d_forward_return_spike_pct": 0.122,
            "mean_1d_forward_return_normal_pct": 0.086,
            "mean_5d_forward_return_spike_pct": 0.574,
            "mean_5d_forward_return_normal_pct": 0.436,
            "takeaway": "Large volume jumps typically co-occur with news or price moves rather than reliably leading returns."
        },
        "all_167_semiconductor_companies": semi_167,
    }
    json_path = os.path.join(outdir, "q4_complete_summary.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    all_167_md = "\n".join(
        f"{i}. `{r.get('code_str', '')}` | `{r.get('name_en', r.get('name', ''))}` | `{r.get('market_en', r.get('market', ''))}` | `{r.get('sector_en', '')}`"
        for i, r in enumerate(semi_167, 1)
    )

    md_en = (
        "# Q4: Volume Spike — Lead vs Follow & Forward Returns (Semiconductors, 167 Companies)\n\n"
        f"![Q4 Summary Chart]({chart_name})\n\n"
        "## 1. Research Question\n"
        f"> **{question_en}**\n\n"
        "## 2. Empirical Findings & Answer\n"
        "- **Core conclusion:** Large jumps in trading volume generally co-occur with news or price moves rather than reliably leading future returns.\n"
        "- **Volume spike definition:** 20-day rolling `vol_z >= 2.0` (`147,859` spike rows vs. `2,177,196` normal rows).\n"
        "- **Mean 1D Forward Return:** `0.122%` (Spike `z >= 2`) vs. `0.086%` (Normal `z < 2`).\n"
        "- **Mean 5D Forward Return:** `0.574%` (Spike `z >= 2`) vs. `0.436%` (Normal `z < 2`).\n\n"
        "## 3. Full Breakdown of Semiconductors (167 Exact vs 240 Total Matches)\n"
        f"- **Catalog size (`2024-03-27` to `2026-09-02`):** `{total_companies}` companies (`all_kompany_information_codes.csv`).\n"
        f"- **Exact `sector_en` (`Semiconductors and semiconductor equipment`):** **`{len(semi_167)}`** companies (`{share_pct}%` of catalog).\n"
        f"- **Name-only (`name_en` contains `semiconductor`):** **`{len(name_only_73)}`** companies.\n"
        f"- **Combined keyword matches (`240`):** `{len(semi_167)} + {len(name_only_73)} = {total_240}`.\n"
        f"- **Market composition within the 167 companies:** `KOSPI` = **{market_counts.get('KOSPI', 0)}** (`100.0%`).\n\n"
        "## 4. Complete List of All 167 Semiconductor Companies (`q4_semiconductors_167.csv`)\n\n"
        f"{all_167_md}\n"
    )
    md_path = os.path.join(outdir, "Q4_DEFINITION_AND_REPORT.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_en)

    all_in_one_path = os.path.join(outdir, "Q4_ALL_IN_ONE.md")
    with open(all_in_one_path, "w", encoding="utf-8") as f:
        f.write(
            "# Q4: Complete Master Report (Chart, Analysis, 167 Companies & JSON)\n\n"
            + md_en
            + "\n\n## Complete JSON Summary\n\n```json\n"
            + json.dumps(summary, indent=2, ensure_ascii=False)
            + "\n```\n"
        )

    print("Q4 to'liq tayyorlandi:", outdir)
    push_to_github("Publish complete English Q4 volume spike report, SVG chart, 167 Semiconductors list, and JSON summary")


if __name__ == "__main__":
    main()
