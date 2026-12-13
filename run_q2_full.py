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

    semi_companies_count = 0
    total_companies_in_list = 0
    if os.path.exists(comp_path):
        with open(comp_path, encoding="utf-8-sig", errors="replace") as f:
            reader = csv.DictReader(f)
            sec_cols = [c for c in (reader.fieldnames or []) if any(k in c.lower() for k in ["sector", "industry", "업종", "섹터"])]
            for r in reader:
                total_companies_in_list += 1
                joined = " ".join((r.get(c) or "") for c in sec_cols).lower()
                if "semiconductor" in joined or "반도체" in joined:
                    semi_companies_count += 1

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

    result = {
        "question": "Q2: Did the gap in returns between sectors widen or narrow? (Focus: Semiconductors and semiconductor equipment)",
        "focus_sector": focus_sector,
        "semiconductors_universe": {
            "companies_in_sector": semi_companies_count,
            "total_companies_in_master_csv": total_companies_in_list,
            "dispersion_rows_for_semiconductors": semi_disp_rows,
        },
        "sector_return_gap_analysis": {
            "local_sector_rows_count": len(rows),
            "mean_min": min(means) if means else None,
            "mean_max": max(means) if means else None,
            "mean_range_max_minus_min": gap_all,
            "across_sector_mean_stdev": round(statistics.stdev(means), 8) if len(means) >= 2 else None,
            "average_within_sector_std": round(statistics.mean(stds), 8) if stds else None,
            "highest_mean_sector": top_sec,
            "lowest_mean_sector": bot_sec,
        },
        "time_series_note": (
            "Lokal fayllarda kunlik/davriy ketma-ket daromad seriyasi yo'q; tafovutning davr davomida kengayishi yoki torayishini "
            "vaqt o'qi bo'yicha aniq tasdiqlash uchun kunlik/davriy panel ma'lumotlari zarur."
        ),
        "sectors": rows,
    }

    with open(os.path.join(outdir, "q2_complete_summary.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    md = "# Q2: Return Gap & Semiconductors Focus\n\n"
    md += f"- **Focus Sector:** {focus_sector} ({semi_companies_count} companies out of {total_companies_in_list} in master CSV)\n"
    md += f"- **Local sector dispersion rows:** {len(rows)}\n"
    if top_sec and bot_sec and gap_all is not None:
        md += f"- **Highest mean sector:** {top_sec['sector']} ({top_sec['mean']:.6f})\n"
        md += f"- **Lowest mean sector:** {bot_sec['sector']} ({bot_sec['mean']:.6f})\n"
        md += f"- **Cross-sector mean spread (max - min):** {gap_all:.6f}\n"
    md += "- **Chart:** `q2_sector_return_gap.svg`\n"
    with open(os.path.join(outdir, "Q2_DEFINITION_AND_REPORT.md"), "w", encoding="utf-8") as f:
        f.write(md)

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

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">'
        f'<rect width="100%" height="100%" fill="#ffffff"/>'
        f'<text x="80" y="36" font-size="16" font-weight="bold" fill="#111">Q2: Sector Mean Return Gap (Semiconductors Focus)</text>'
        f'<line x1="70" y1="{base_y}" x2="{w - 50}" y2="{base_y}" stroke="#666" stroke-width="1.2"/>'
        + "".join(svg_parts)
        + "</svg>"
    )
    with open(os.path.join(outdir, "q2_sector_return_gap.svg"), "w", encoding="utf-8") as f:
        f.write(svg)

    print("Q2 tayyor! Semiconductors kompaniyalari:", semi_companies_count, "| Sektor qatorlari:", len(rows))
    push_to_github("Update Q2 focused on Semiconductors and sector return gap")


if __name__ == "__main__":
    main()
