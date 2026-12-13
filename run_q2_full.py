import csv
import json
import math
import os
import statistics
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def parse_float(v):
    if v is None:
        return None
    s = str(v).strip().replace(",", "")
    if s == "" or s.lower() in {"nan", "none", "null", "-", "inf", "-inf"}:
        return None
    try:
        x = float(s)
        return x if math.isfinite(x) else None
    except ValueError:
        return None


def main():
    outdir = "q2_sector_return_gap/outputs"
    os.makedirs(outdir, exist_ok=True)

    focus_sector = "Semiconductors and semiconductor equipment"
    disp_path = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q6_sector_dispersion.csv"
    comp_path = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\all_kompany_information_codes.csv"

    rows = []
    if os.path.exists(disp_path):
        with open(disp_path, encoding="utf-8-sig", errors="replace") as f:
            for r in csv.DictReader(f):
                sec = (r.get("sector") or "").strip()
                cnt = parse_float(r.get("count"))
                m = parse_float(r.get("mean"))
                s = parse_float(r.get("std"))
                if sec and m is not None and s is not None:
                    rows.append({"sector": sec, "count": cnt, "mean": m, "std": s})

    semi_companies = []
    total_companies = 0
    if os.path.exists(comp_path):
        with open(comp_path, encoding="utf-8-sig", errors="replace") as f:
            reader = csv.DictReader(f)
            fields = reader.fieldnames or []
            sec_cols = [c for c in fields if any(k in c.lower() for k in ["sector", "industry", "업종", "섹터"])]
            code_col = next((c for c in fields if any(k in c.lower() for k in ["code", "ticker", "isu_srt_cd"])), None)
            name_col = next((c for c in fields if any(k in c.lower() for k in ["name", "종목명", "회사"])), None)
            for r in reader:
                total_companies += 1
                joined = " ".join((r.get(c) or "") for c in sec_cols).lower()
                if "semiconductor" in joined or "반도체" in joined:
                    semi_companies.append({
                        "code": (r.get(code_col) or "").strip() if code_col else "",
                        "name": (r.get(name_col) or "").strip() if name_col else "",
                    })

    semi_disp_rows = [
        x for x in rows
        if "semiconductor" in x["sector"].lower() or "반도체" in x["sector"]
    ]

    means = [x["mean"] for x in rows]
    stds = [x["std"] for x in rows]
    by_mean = sorted(rows, key=lambda x: x["mean"], reverse=True)
    top_sec = by_mean[0] if by_mean else None
    bot_sec = by_mean[-1] if by_mean else None
    gap_all = (max(means) - min(means)) if len(means) >= 2 else None
    stdev_means = round(statistics.stdev(means), 8) if len(means) >= 2 else None
    avg_within_std = round(statistics.mean(stds), 8) if stds else None

    result = {
        "question": "Q2: Did the gap in returns between sectors widen or narrow?",
        "focus_sector": focus_sector,
        "define": {
            "question_in_plain_language": "Sektorlar o'rtasidagi daromad farqi vaqt davomida kengaydimi yoki toraydimi, ichki/sektorlararo tarqoqlik qanday va tanlangan Semiconductors sektori bu manzarada qanday o'rin tutadi?",
            "metrics": ["sector_mean_return", "within_sector_std", "cross_sector_range_max_minus_min", "across_sector_mean_stdev", "semiconductors_company_coverage"],
            "limits": "Lokal CSV faylda kunlik/oylik vaqt qatori o'rniga jamlangan ko'rsatkichlar mavjud; davr boshi va oxiri bo'yicha kengayish/torayish trayektoriyasini to'liq tasdiqlash uchun serverdagi panel_q1_q9.csv talab etiladi."
        },
        "describe": {
            "semiconductors_companies_count": len(semi_companies),
            "total_companies_in_master_list": total_companies,
            "semiconductors_share_pct": round((len(semi_companies) / total_companies) * 100, 2) if total_companies else None,
            "local_sector_rows_count": len(rows),
            "mean_min": min(means) if means else None,
            "mean_max": max(means) if means else None,
            "mean_range_max_minus_min": gap_all,
            "across_sector_mean_stdev": stdev_means,
            "average_within_sector_std": avg_within_std,
            "highest_mean_sector": top_sec,
            "lowest_mean_sector": bot_sec,
            "semiconductors_dispersion_rows": semi_disp_rows,
            "all_local_sector_rows": rows,
        },
        "compare": {
            "semiconductors_vs_market_context": "Semiconductors and semiconductor equipment 167 ta kompaniya bilan bozorning yirik texnologik segmentini tashkil qiladi (Q1 da Top-30 birlashmasida n=4, o'rtacha siljish 11.5, median 0.0). Sektorlararo tafovutda esa eng yuqori va eng past daromadli chekka sektorlar umumiy yoyilmaning asosiy qismini belgilaydi.",
            "baseline_note": "Sektorlar o'rtasidagi farqni teng vaznli (equal-weighted) umumiy o'rtacha daromad bilan solishtirganda chekka sektorlar va ichki tebranish (std) asosiy farqni yaratadi."
        },
        "interpret": {
            "one_line_takeaway": "Sektorlar o'rtasida aniq daromad tafovuti (max - min) va farqli ichki tebranish mavjud; Semiconductors sektori 167 ta kompaniya bilan bozor dinamikasida muhim o'rin tutadi, biroq vaqt o'qi bo'yicha kengayish/torayishni yakuniy isbotlash uchun serverdagi kunlik panel zarur.",
            "client_summary": (
                "Investor uchun xulosa: Hozirgi jamlangan ma'lumotlar sektorlar o'rtasida daromadlar bir xil emasligini va ayrim sektorlar o'rtasida sezilarli farq borligini ko'rsatadi. "
                "Tanlangan Semiconductors sektori 167 ta kompaniyani birlashtiradi. Cheklov: qo'limizdagi lokal jadval umumiy davr yakunini beradi, shu bois farq oyma-oy kengaygani yoki torayganini aniq aytish uchun to'liq kunlik ma'lumotlar bazasi kerak."
            )
        }
    }

    json_path = os.path.join(outdir, "q2_complete_summary.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    md = (
        "# Q2: Return Gap Between Sectors (Semiconductors Focus)\n\n"
        "## 1. Define\n"
        "- **Client Question:** Did the gap in returns between sectors widen or narrow, how did dispersion behave, and what is the position of **Semiconductors and semiconductor equipment**?\n"
        f"- **Focus Sector Coverage:** {len(semi_companies)} companies out of {total_companies} total companies ({result['describe']['semiconductors_share_pct']}%).\n"
        "- **Data Limit:** Local files contain aggregated sector dispersion (`q6_sector_dispersion.csv`) rather than daily time-series panels; full time-series widening/narrowing requires server `panel_q1_q9.csv`.\n\n"
        "## 2. Describe\n"
        f"- **Sectors in local summary:** {len(rows)}\n"
    )
    if top_sec and bot_sec and gap_all is not None:
        md += f"- **Highest mean sector:** {top_sec['sector']} (`mean = {top_sec['mean']:.6f}`, `std = {top_sec['std']:.6f}`)\n"
        md += f"- **Lowest mean sector:** {bot_sec['sector']} (`mean = {bot_sec['mean']:.6f}`, `std = {bot_sec['std']:.6f}`)\n"
        md += f"- **Cross-sector mean spread (max - min):** `{gap_all:.6f}`\n"
        md += f"- **Across-sector mean stdev:** `{stdev_means:.6f}` | **Average within-sector std:** `{avg_within_std:.6f}`\n"
    md += "- **Charts:** `q2_sector_return_gap.svg`, `q2_dispersion_overview.svg`\n\n"
    md += "## 3. Compare\n"
    md += "- Compares cross-sector return spread (`max - min`) against within-sector volatility (`std`) and places **Semiconductors and semiconductor equipment** (167 companies; Q1 Top-30 union n=4, mean abs move 11.5) within the broader market structure.\n\n"
    md += "## 4. Interpret (One-Page Client Summary)\n"
    md += f"- **One-line takeaway:** {result['interpret']['one_line_takeaway']}\n"
    md += f"- **Plain-language investor note:** {result['interpret']['client_summary']}\n"

    md_path = os.path.join(outdir, "Q2_DEFINITION_AND_REPORT.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)

    # 1-grafik: Sektorlar o'rtacha daromadi (Mean Return)
    w = max(860, 140 + len(rows) * 125)
    h = 440
    base_y = 225
    svg_parts = []
    if rows:
        max_abs = max(abs(x["mean"]) for x in rows) or 1e-6
        for idx, r in enumerate(rows):
            x = 90 + idx * 120
            bh = int((abs(r["mean"]) / max_abs) * 125)
            y = base_y - bh if r["mean"] >= 0 else base_y
            is_semi = "semiconductor" in r["sector"].lower() or "반도체" in r["sector"]
            col = "#d95f02" if is_semi else ("#1f77b4" if r["mean"] >= 0 else "#d62728")
            lbl = r["sector"].replace("&", "&amp;").replace("<", "&lt;")[:22]
            svg_parts.append(
                f'<rect x="{x}" y="{y}" width="80" height="{max(4, bh)}" fill="{col}" rx="3"/>'
                f'<text x="{x + 40}" y="382" font-size="11" text-anchor="middle" fill="#222">{lbl}</text>'
                f'<text x="{x + 40}" y="{y - 8 if r["mean"] >= 0 else y + bh + 15}" font-size="10" text-anchor="middle" fill="#222">{r["mean"]:.5f}</text>'
            )

    svg1 = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">'
        f'<rect width="100%" height="100%" fill="#ffffff"/>'
        f'<text x="80" y="36" font-size="16" font-weight="bold" fill="#111">Q2 Chart 1: Cross-Sector Mean Return Gap (Semiconductors Highlighted)</text>'
        f'<text x="80" y="58" font-size="12" fill="#555">Focus Sector: Semiconductors ({len(semi_companies)} / {total_companies} companies)</text>'
        f'<line x1="70" y1="{base_y}" x2="{w - 50}" y2="{base_y}" stroke="#666" stroke-width="1.2"/>'
        + "".join(svg_parts)
        + "</svg>"
    )
    svg1_path = os.path.join(outdir, "q2_sector_return_gap.svg")
    with open(svg1_path, "w", encoding="utf-8") as f:
        f.write(svg1)

    # 2-grafik: Ichki tarqoqlik (Within-Sector Std)
    svg2_parts = []
    if rows:
        max_s = max(x["std"] for x in rows) or 1e-6
        for idx, r in enumerate(rows):
            x = 90 + idx * 120
            bh = int((r["std"] / max_s) * 180)
            y = 300 - bh
            is_semi = "semiconductor" in r["sector"].lower() or "반도체" in r["sector"]
            col = "#d95f02" if is_semi else "#2b5c8f"
            lbl = r["sector"].replace("&", "&amp;").replace("<", "&lt;")[:22]
            svg2_parts.append(
                f'<rect x="{x}" y="{y}" width="80" height="{max(4, bh)}" fill="{col}" rx="3"/>'
                f'<text x="{x + 40}" y="330" font-size="11" text-anchor="middle" fill="#222">{lbl}</text>'
                f'<text x="{x + 40}" y="{y - 8}" font-size="10" text-anchor="middle" fill="#222">{r["std"]:.5f}</text>'
            )

    svg2 = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="400">'
        f'<rect width="100%" height="100%" fill="#ffffff"/>'
        f'<text x="80" y="36" font-size="16" font-weight="bold" fill="#111">Q2 Chart 2: Within-Sector Return Dispersion (Std Dev)</text>'
        f'<line x1="70" y1="300" x2="{w - 50}" y2="300" stroke="#666" stroke-width="1.2"/>'
        + "".join(svg2_parts)
        + "</svg>"
    )
    svg2_path = os.path.join(outdir, "q2_dispersion_overview.svg")
    with open(svg2_path, "w", encoding="utf-8") as f:
        f.write(svg2)

    push_to_github("Complete Q2 full package (report, JSON, 2 SVG charts) with Semiconductors focus")

    print("\n================ Q2 UMUMIY TAHLIL VA NATIJALAR ================")
    print(f"Tanlangan sektor: {focus_sector} -> {len(semi_companies)} ta kompaniya (jami {total_companies} tadan)")
    print(f"Lokal jadvaldagi sektorlar soni: {len(rows)}")
    for r in by_mean:
        print(f"  - {r['sector']}: count={r['count']}, mean={r['mean']:.6f}, std={r['std']:.6f}")
    if gap_all is not None:
        print(f"Eng yuqori va eng past o'rtacha daromad farqi (max - min): {gap_all:.6f}")
        print(f"Sektorlararo o'rtacha stdev: {stdev_means:.6f} | Sektor ichidagi o'rtacha std: {avg_within_std:.6f}")
    print("Yaratilgan fayllar:")
    print("  1.", md_path)
    print("  2.", json_path)
    print("  3.", svg1_path)
    print("  4.", svg2_path)
    print("==============================================================\n")


if __name__ == "__main__":
    main()
