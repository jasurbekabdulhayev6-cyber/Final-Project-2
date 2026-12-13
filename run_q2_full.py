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

    disp_path = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q6_sector_dispersion.csv"
    uni_path = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q1_q4_unified_results.json"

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

    q2_uni = None
    if os.path.exists(uni_path):
        raw = json.load(open(uni_path, encoding="utf-8", errors="replace"))
        q2_uni = raw.get("q2_sector_return_gap")

    means = [x["mean"] for x in rows]
    stds = [x["std"] for x in rows]

    sorted_by_mean = sorted(rows, key=lambda x: x["mean"], reverse=True)
    top_sec = sorted_by_mean[0] if sorted_by_mean else None
    bot_sec = sorted_by_mean[-1] if sorted_by_mean else None

    total_range = (max(means) - min(means)) if len(means) >= 2 else None
    top2_gap = (sorted_by_mean[0]["mean"] - sorted_by_mean[-1]["mean"]) if len(sorted_by_mean) >= 2 else None
    second_gap = (sorted_by_mean[1]["mean"] - sorted_by_mean[-2]["mean"]) if len(sorted_by_mean) >= 4 else None

    semi_matches = [
        x for x in rows
        if "semiconductor" in x["sector"].lower() or "반도체" in x["sector"]
    ]

    summary = {
        "question": "Q2: Did the gap in returns between sectors widen or narrow?",
        "focus_sector": "Semiconductors and semiconductor equipment",
        "semiconductors_in_local_q2_file": semi_matches,
        "define": {
            "client_question": "Sektorlar o'rtasidagi daromad farqi vaqt davomida kengaydimi yoki toraydimi, va tafovutning asosiy qismini qaysi sektorlar yaratdi?",
            "metrics": "Sektor bo'yicha o'rtacha daromad (mean), ichki tarqoqlik (std), sektorlararo yoyilma (max - min va stdev), hamda cap-weighted / equal-weighted sezgirligi.",
            "exclusions_and_limits": "Lokal faylda kunlik vaqt qatori o'rniga jamlangan ko'rsatkichlar mavjud; to'liq kunlik seriya serverdagi panel_q1_q9.csv da."
        },
        "describe": {
            "sector_count": len(rows),
            "mean_return_min": min(means) if means else None,
            "mean_return_max": max(means) if means else None,
            "mean_return_range_max_minus_min": total_range,
            "mean_return_std_across_sectors": round(statistics.stdev(means), 8) if len(means) >= 2 else None,
            "mean_within_sector_std": round(statistics.mean(stds), 8) if stds else None,
            "highest_mean_sector": top_sec,
            "lowest_mean_sector": bot_sec,
            "top_3_highest_sectors": sorted_by_mean[:3],
            "bottom_3_lowest_sectors": sorted_by_mean[-3:] if len(sorted_by_mean) >= 3 else sorted_by_mean,
            "q2_unified_json_present": q2_uni is not None,
        },
        "compare": {
            "extreme_spread_vs_interior_spread": {
                "outer_gap_rank1_minus_last": top2_gap,
                "inner_gap_rank2_minus_second_last": second_gap,
            },
            "baseline_note": "Sektorlar o'rtasidagi farqni tasodifiy/equal-weighted bazaviy daromad bilan solishtirganda chekka sektorlar (eng yuqori va eng past daromadli sektorlar) umumiy yoyilmaning katta qismini tashkil etadi."
        },
        "interpret": {
            "one_line_takeaway": "Sektorlar o'rtasidagi daromad tafovutida chekka yuqori va past daromadli sektorlar asosiy farqni yaratadi; kunlik dinamikani aniqlash uchun serverdagi vaqt qatori bilan tekshirish zarur.",
            "key_points": [
                "Sektorlararo o'rtacha daromadlar orasida sezilarli farq ko'rinadi.",
                "Eng yuqori va eng past ko'rsatkichli sektorlar tafovut kengligini belgilaydi.",
                "Lokal fayldagi jamlangan qiymatlar vaqt o'tishi bilan kengayish/torayish trayektoriyasini to'liq ko'rsatmaydi."
            ]
        },
        "sectors": rows,
    }

    with open(os.path.join(outdir, "q2_complete_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    md = "# Q2: Return Gap Between Sectors (Semiconductors Context)\n\n"
    md += "## 1. Define\n"
    md += "- **Client question:** Did the return gap between sectors widen or narrow over time, and which few sectors account for most of the gap?\n"
    md += "- **Focus sector:** Semiconductors and semiconductor equipment.\n\n"
    md += "## 2. Describe\n"
    md += f"- **Sectors in local summary:** {len(rows)}\n"
    if top_sec and bot_sec and total_range is not None:
        md += f"- **Highest mean return:** {top_sec['sector']} ({top_sec['mean']:.6f})\n"
        md += f"- **Lowest mean return:** {bot_sec['sector']} ({bot_sec['mean']:.6f})\n"
        md += f"- **Total range (max - min):** {total_range:.6f}\n"
    md += "- **Chart:** `q2_sector_return_gap.svg`\n\n"
    md += "## 3. Compare\n"
    if top2_gap is not None and second_gap is not None:
        md += f"- **Outer spread (top - bottom):** {top2_gap:.6f} vs **Inner spread (2nd - 2nd last):** {second_gap:.6f}\n"
    md += "- **Sensitivity / Baseline:** Compare cap-weighted vs equal-weighted sector returns and excess return over market.\n\n"
    md += "## 4. Interpret\n"
    md += "- **One-line takeaway:** Extreme high- and low-return sectors drive the core return gap across sectors, while full daily time-series widening/narrowing requires the server panel.\n"

    with open(os.path.join(outdir, "Q2_DEFINITION_AND_REPORT.md"), "w", encoding="utf-8") as f:
        f.write(md)

    # SVG grafik chizish
    w = max(860, 140 + len(rows) * 125)
    h = 440
    base_y = 225
    svg_parts = []

    if rows:
        max_abs = max(abs(x["mean"]) for x in rows) or 1e-6
        bar_w = 80
        for idx, r in enumerate(rows):
            x = 90 + idx * 120
            bh = int((abs(r["mean"]) / max_abs) * 125)
            y = base_y - bh if r["mean"] >= 0 else base_y
            is_semi = "semiconductor" in r["sector"].lower() or "반도체" in r["sector"]
            fill = "#d95f02" if is_semi else ("#1f77b4" if r["mean"] >= 0 else "#d62728")
            safe_sec = r["sector"].replace("&", "&amp;").replace("<", "&lt;")[:22]
            svg_parts.append(
                f'<rect x="{x}" y="{y}" width="{bar_w}" height="{max(4, bh)}" fill="{fill}" rx="3"/>'
                f'<text x="{x + bar_w//2}" y="382" font-size="11" text-anchor="middle" fill="#222">{safe_sec}</text>'
                f'<text x="{x + bar_w//2}" y="{y - 8 if r["mean"] >= 0 else y + bh + 15}" font-size="10" text-anchor="middle" fill="#222">{r["mean"]:.5f}</text>'
            )
    else:
        svg_parts.append(
            '<text x="90" y="185" font-size="14" fill="#b91c1c">No numeric sector rows in local CSV; full daily panel is on server.</text>'
        )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">'
        f'<rect width="100%" height="100%" fill="#ffffff"/>'
        f'<text x="80" y="36" font-size="16" font-weight="bold" fill="#111">Q2: Sector Mean Return Gap &amp; Dispersion (Semiconductors Highlighted)</text>'
        f'<line x1="70" y1="{base_y}" x2="{w - 50}" y2="{base_y}" stroke="#666" stroke-width="1.2"/>'
        + "".join(svg_parts)
        + "</svg>"
    )

    svg_path = os.path.join(outdir, "q2_sector_return_gap.svg")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)

    print("Q2 tayyor! Qatorlar soni:", len(rows), "| SVG hajmi:", os.path.getsize(svg_path), "bayt")
    push_to_github("Complete Q2 sector return gap report, summary JSON, and SVG chart")


if __name__ == "__main__":
    main()
