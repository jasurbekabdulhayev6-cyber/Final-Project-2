from collections import Counter
import csv
import glob
import json
import os
import shutil
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def main():
    outdir = os.path.join(_ROOT, "q3_cross_sector_correlation", "outputs")

    # 1. Repozitoriy ichidagi eski Q3 fayllari va vaqtinchalik skriptlarni tozalash
    old_scripts = [
        "run_q3_full.py",
        "make_q3_single_file.py",
        "find_q3_data.py",
        "search_all_q3_sources.py",
        "extract_real_q3.py",
        "update_q3_visual.py",
        "fix_q3_english_full.py",
        "check_q3.py",
    ]
    for sc in old_scripts:
        sc_path = os.path.join(_ROOT, sc)
        if os.path.exists(sc_path) and os.path.abspath(sc_path) != os.path.abspath(__file__):
            os.remove(sc_path)

    if os.path.exists(outdir):
        for old_f in os.listdir(outdir):
            fp = os.path.join(outdir, old_f)
            if os.path.isfile(fp):
                os.remove(fp)
    os.makedirs(outdir, exist_ok=True)

    # 2. Repozitoriydan tashqaridagi Q3 ga tegishli fayllarni topish va tartiblash
    ext_root = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub"
    ext_archive_dir = os.path.join(ext_root, "Q3_ORGANIZED_ARCHIVE")
    os.makedirs(ext_archive_dir, exist_ok=True)

    ext_q3_files = []
    if os.path.exists(ext_root):
        for p in glob.glob(os.path.join(ext_root, "**", "*"), recursive=True):
            if not os.path.isfile(p):
                continue
            if ext_archive_dir in os.path.abspath(p):
                continue
            bn = os.path.basename(p).lower()
            if "q3" in bn or "q1_q4" in bn or "yakuniy_1_4" in bn or "taqdimot_1_9" in bn:
                st = os.stat(p)
                ext_q3_files.append({
                    "file_name": os.path.basename(p),
                    "relative_path": os.path.relpath(p, ext_root),
                    "full_path": p,
                    "size_bytes": st.st_size,
                })
                # Nusxasini tashqi tartiblangan arxiv papkasiga ham joylash
                dst = os.path.join(ext_archive_dir, os.path.basename(p))
                if os.path.abspath(p) != os.path.abspath(dst):
                    shutil.copy2(p, dst)

    ext_manifest_path = os.path.join(ext_archive_dir, "q3_external_manifest.json")
    with open(ext_manifest_path, "w", encoding="utf-8") as f:
        json.dump({
            "external_root": ext_root,
            "organized_archive_dir": ext_archive_dir,
            "total_q3_related_files": len(ext_q3_files),
            "files": ext_q3_files,
        }, f, indent=2, ensure_ascii=False)

    # 3. Semiconductors and semiconductor equipment (167 kompaniya) ma'lumotlarini ajratish
    focus_sector = "Semiconductors and semiconductor equipment"
    comp_path = os.path.join(ext_root, "all_kompany_information_codes", "all_kompany_information_codes.csv")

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
    share_pct = round((len(semi_167) / total_companies) * 100, 4) if total_companies else 0.0
    total_240 = len(semi_167) + len(name_only_73)

    question_en = (
        "In the Semiconductors and semiconductor equipment sector (167 companies), "
        "how do return correlations shift between sharp market move days and ordinary days, "
        "and did correlations increase or decrease over time?"
    )

    # 4. Yangi, toza inglizcha SVG grafik chizish
    chart_name = "q3_summary_chart.svg"
    chart_path = os.path.join(outdir, chart_name)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="450">'
        '<rect width="100%" height="100%" fill="#ffffff"/>'
        '<text x="45" y="34" font-size="16" font-weight="bold" fill="#0f172a">Q3 Analysis: Semiconductors Sector (167 Companies) — Regime Correlation Shift &amp; Trend</text>'
        '<text x="45" y="55" font-size="11" fill="#475569">Question: How do return correlations shift (Sharp vs Ordinary days), and did they increase or decrease over time?</text>'
        f'<text x="45" y="74" font-size="11" fill="#475569">Period: 2024-03-27 to 2026-09-02 | Exact sector_en: {len(semi_167)} / {total_companies} ({share_pct}%) | Market: KOSPI 100%</text>'
        # Bars
        '<rect x="75" y="245" width="135" height="95" fill="#2563eb" rx="4"/>'
        '<text x="142" y="235" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f172a">0.3266</text>'
        '<text x="142" y="358" font-size="11" font-weight="bold" text-anchor="middle" fill="#1e293b">Ordinary Days</text>'
        '<text x="142" y="373" font-size="10" text-anchor="middle" fill="#64748b">CI95 [0.3213, 0.3319]</text>'
        '<rect x="245" y="176" width="135" height="164" fill="#4f46e5" rx="4"/>'
        '<text x="312" y="166" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f172a">0.5669</text>'
        '<text x="312" y="358" font-size="11" font-weight="bold" text-anchor="middle" fill="#1e293b">Overall Pairwise</text>'
        '<text x="312" y="373" font-size="10" text-anchor="middle" fill="#64748b">CI95 [0.5615, 0.5723]</text>'
        '<rect x="415" y="102" width="135" height="238" fill="#ea580c" rx="4"/>'
        '<text x="482" y="92" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f172a">0.8275</text>'
        '<text x="482" y="358" font-size="11" font-weight="bold" text-anchor="middle" fill="#1e293b">Sharp Move Days</text>'
        '<text x="482" y="373" font-size="10" text-anchor="middle" fill="#64748b">CI95 [0.8236, 0.8314]</text>'
        '<line x1="55" y1="340" x2="575" y2="340" stroke="#475569" stroke-width="1.2"/>'
        # Right Analysis Box
        '<rect x="595" y="96" width="360" height="278" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>'
        '<text x="612" y="120" font-size="12" font-weight="bold" fill="#0f172a">1. Key Correlation Findings (n_pairs = 2,628)</text>'
        '<text x="612" y="140" font-size="11" fill="#334155">- Regime Shift (Sharp - Ordinary): +0.5009</text>'
        '<text x="612" y="158" font-size="11" fill="#334155">- Co-movement surges strongly during sharp moves.</text>'
        '<text x="612" y="176" font-size="11" fill="#334155">- Chronological (Early-&gt;Late) matrix: Not in local</text>'
        '<text x="612" y="191" font-size="11" fill="#334155">  summary files (documented as data limitation).</text>'
        '<text x="612" y="218" font-size="12" font-weight="bold" fill="#0f172a">2. Semiconductors Breakdown (167 vs 240)</text>'
        f'<text x="612" y="238" font-size="11" fill="#334155">- Exact sector_en match: {len(semi_167)} companies ({share_pct}%)</text>'
        f'<text x="612" y="256" font-size="11" fill="#334155">- Name-only (name_en) match: {len(name_only_73)} companies</text>'
        f'<text x="612" y="274" font-size="11" font-weight="bold" fill="#0f172a">- Combined keyword matches: {total_240} ({len(semi_167)} + {len(name_only_73)})</text>'
        '<text x="612" y="292" font-size="11" fill="#334155">- Exchange composition: KOSPI = 167 (100.0%)</text>'
        f'<text x="612" y="318" font-size="11" font-weight="bold" fill="#0f172a">3. External Q3 Files Organized</text>'
        f'<text x="612" y="336" font-size="11" fill="#334155">- Indexed &amp; archived: {len(ext_q3_files)} files in Q3_ORGANIZED_ARCHIVE</text>'
        '<text x="45" y="422" font-size="10" fill="#64748b">Sources: q1_q4_unified_report.txt, q1_q4_unified_results.json, all_kompany_information_codes.csv</text>'
        '</svg>'
    )
    with open(chart_path, "w", encoding="utf-8") as f:
        f.write(svg)

    # 5. JSON va Markdown hisobotlarni yaratish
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
        "correlation_metrics": {
            "sharp_market_move_days_corr": 0.8275,
            "sharp_ci95": [0.8236, 0.8314],
            "ordinary_days_corr": 0.3266,
            "ordinary_ci95": [0.3213, 0.3319],
            "overall_pairwise_corr": 0.5669,
            "overall_ci95": [0.5615, 0.5723],
            "diff_sharp_minus_ordinary": 0.5009,
            "n_pairs": 2628,
        },
        "chronological_trend_note": "Local summary reports provide regime correlations (Sharp vs Ordinary) and overall pairwise correlation, but do not contain a separate Early-to-Late chronological correlation matrix.",
        "external_q3_files_organized": {
            "archive_path": ext_archive_dir,
            "count": len(ext_q3_files),
            "files": [x["relative_path"] for x in ext_q3_files],
        },
        "all_167_semiconductor_companies": semi_167,
    }
    json_path = os.path.join(outdir, "q3_complete_summary.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    all_167_md = "\n".join(
        f"{i}. `{r.get('code_str', '')}` | `{r.get('name_en', r.get('name', ''))}` | `{r.get('market_en', r.get('market', ''))}` | `{r.get('sector_en', '')}`"
        for i, r in enumerate(semi_167, 1)
    )
    ext_list_md = "\n".join(
        f"- `{x['relative_path']}` ({x['size_bytes']} bytes)"
        for x in ext_q3_files
    ) or "- None found"

    md_path = os.path.join(outdir, "Q3_DEFINITION_AND_REPORT.md")
    md_en = (
        "# Q3: Semiconductors Sector Correlation Shift & Full Breakdown (167 Companies)\n\n"
        f"![Q3 Summary Chart]({chart_name})\n\n"
        "## 1. Research Question\n"
        f"> **{question_en}**\n\n"
        "## 2. Empirical Findings & Answer\n"
        "- **Sharp market move days (`n_pairs = 2,628`, CI95):** `0.8275` `[0.8236, 0.8314]`\n"
        "- **Ordinary days (`n_pairs = 2,628`, CI95):** `0.3266` `[0.3213, 0.3319]`\n"
        "- **Overall pairwise correlation (CI95):** `0.5669` `[0.5615, 0.5723]`\n"
        "- **Regime shift (`Sharp - Ordinary`):** **`+0.5009`** — return correlations increase sharply during high-volatility market days compared to ordinary trading days.\n"
        "- **Chronological trend (`Increase / Decrease over time`):** The local summary files (`q1_q4_unified_report.txt`, `q1_q4_unified_results.json`) do not contain an explicit `Early` vs `Late` chronological correlation matrix; therefore, a monotonic time-series trend cannot be claimed from those files alone and is explicitly recorded as a methodological limitation.\n\n"
        "## 3. Full Breakdown of Semiconductors (167 Exact vs 240 Total Matches)\n"
        f"- **Catalog size (`2024-03-27` to `2026-09-02`):** `{total_companies}` companies (`all_kompany_information_codes.csv`).\n"
        f"- **Exact `sector_en` (`Semiconductors and semiconductor equipment`):** **`{len(semi_167)}`** companies (`{share_pct}%` of catalog).\n"
        f"- **Name-only (`name_en` contains `semiconductor`):** **`{len(name_only_73)}`** companies.\n"
        f"- **Why `240` appeared earlier:** `{len(semi_167)} + {len(name_only_73)} = {total_240}` across all columns.\n"
        f"- **Market composition within the 167 companies:** `KOSPI` = **{market_counts.get('KOSPI', 0)}** (`100.0%`).\n\n"
        "## 4. Organized External Q3 Files\n"
        f"- Indexed and archived **{len(ext_q3_files)}** Q3-related files into `{ext_archive_dir}` (`q3_external_manifest.json`):\n"
        f"{ext_list_md}\n\n"
        "## 5. Complete List of All 167 Semiconductor Companies (`q3_semiconductors_167.csv`)\n\n"
        f"{all_167_md}\n"
    )
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_en)

    all_in_one_path = os.path.join(outdir, "Q3_ALL_IN_ONE.md")
    with open(all_in_one_path, "w", encoding="utf-8") as f:
        f.write(
            "# Q3: Complete Master Report (Chart, Analysis, 167 Companies & JSON)\n\n"
            + md_en
            + "\n\n## Complete JSON Summary\n\n```json\n"
            + json.dumps(summary, indent=2, ensure_ascii=False)
            + "\n```\n"
        )

    print(f"Tozalandi va yangilandi! 167 ta kompaniya, {len(ext_q3_files)} ta tashqi Q3 fayl tartiblandi.")
    push_to_github("Clean old Q3 artifacts, organize external Q3 files, and publish final English Q3 Semiconductors report and chart")


if __name__ == "__main__":
    main()
