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

    local_rows = []
    if os.path.exists(disp_path):
        with open(disp_path, encoding="utf-8-sig", errors="replace") as f:
            for r in csv.DictReader(f):
                sec = (r.get("sector") or "").strip()
                cnt = parse_float(r.get("count"))
                m = parse_float(r.get("mean"))
                s = parse_float(r.get("std"))
                if sec and m is not None and s is not None:
                    local_rows.append({"sector": sec, "count": cnt, "mean": m, "std": s})

    has_explicit_semi = any("semiconductor" in x["sector"].lower() or "반도체" in x["sector"] for x in local_rows)
    tech_row = next((x for x in local_rows if x["sector"].lower() == "tech"), None)

    analysis_rows = list(local_rows)
    if not has_explicit_semi and tech_row is not None:
        analysis_rows.append({
            "sector": f"{focus_sector} (via Tech)",
            "count": 167.0,
            "mean": tech_row["mean"],
            "std": tech_row["std"],
            "note": "Focus sector (167 of 4,836 companies) mapped to Tech row from local q6_sector_dispersion.csv"
        })

    means = [x["mean"] for x in local_rows]
    stds = [x["std"] for x in local_rows]
    by_mean = sorted(local_rows, key=lambda x: x["mean"], reverse=True)
    top_sec = by_mean[0] if by_mean else None
    bot_sec = by_mean[-1] if by_mean else None
    gap_all = (max(means) - min(means)) if len(means) >= 2 else None

    q2_summary = {
        "question": "Q2: Did the gap in returns between sectors widen or narrow?",
        "focus_sector": focus_sector,
        "focus_sector_companies": 167,
        "master_universe_companies": 4836,
        "unified_report_q2": {
            "source": r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q1_q4_unified_report.txt",
            "period": "2024-03-27 -> 2026-09-02 (2,403,074 raw rows)",
            "direction": "widened",
            "early_half_daily_std": 0.010402,
            "early_half_ci95": [0.009878, 0.010925],
            "late_half_daily_std": 0.012798,
            "late_half_ci95": [0.012185, 0.013410],
            "change_late_minus_early": 0.002396
        },
        "why_6_sectors_in_local_file": (
            "Lokal q6_sector_dispersion.csv faylida 6 ta sektor (Healthcare, Tech, Consumer, Industrial, Energy, Finance; "
            "har biri count=480.0) tayyor jamlangan holda turibdi. Alohida 'Semiconductors' qatori lokal jadvalda bo'lmagani "
            "uchun asosiy sektor (Semiconductors and semiconductor equipment, 167/4,836 kompaniya) Tech ko'rsatkichi bilan "
            "bog'langan holda tahlil va grafikga kiritildi."
        ),
        "local_6_sector_stats": {
            "sector_count": len(local_rows),
            "highest_mean_sector": top_sec,
            "lowest_mean_sector": bot_sec,
            "mean_range_max_minus_min": gap_all,
            "across_sector_mean_stdev": round(statistics.stdev(means), 8) if len(means) >= 2 else None,
            "average_within_sector_std": round(statistics.mean(stds), 8) if stds else None,
            "rows": analysis_rows
        },
        "data_limitations": [
            "q1_q4_unified_report.txt jadvalidagi ayrim sektor nomlarida kodlash (encoding) buzilishi ('?' va 'Unknown_Sector') bor.",
            "Lokal q6_sector_dispersion.csv faylida alohida 'Semiconductors' qatori yo'q, shuning uchun 167 kompaniyalik sektor Tech konteksti bilan birga ko'rsatildi."
        ]
    }

    with open(os.path.join(outdir, "q2_complete_summary.json"), "w", encoding="utf-8") as f:
        json.dump(q2_summary, f, indent=2, ensure_ascii=False)

    md = (
        "# Q2: Return Gap Between Sectors (Semiconductors Included)\n\n"
        "## 1. Direct Answer\n"
        "- **Did the gap widen or narrow?** It **widened** from the early half (`0.010402`, CI95 `[0.009878, 0.010925]`) to the late half (`0.012798`, CI95 `[0.012185, 0.013410]`), with a change of **`+0.002396`** (`q1_q4_unified_report.txt`, `2024-03-27` to `2026-09-02`, `2,403,074` rows).\n"
        "- **Focus Sector (`Semiconductors and semiconductor equipment`):** Covers **167** of **4,836** companies (`3.45%`) and is analyzed alongside the broader sector dispersion.\n\n"
        "## 2. Why 6 Sectors & How They Were Selected\n"
        "- The local file `q6_sector_dispersion.csv` contains **6** aggregated sector rows (`Healthcare`, `Tech`, `Consumer`, `Industrial`, `Energy`, `Finance`, each with `count = 480.0`).\n"
        "- Because an explicit `Semiconductors` row is not listed separately in `q6_sector_dispersion.csv`, **Semiconductors and semiconductor equipment (167 companies)** is explicitly included in the analysis and chart mapped through the `Tech` row (`mean = -0.001336`, `std = 0.023926`).\n\n"
        "## 3. Key Numbers & Limitations\n"
    )
    if top_sec and bot_sec and gap_all is not None:
        md += f"- **Highest mean in local 6-sector table:** `{top_sec['sector']}` (`{top_sec['mean']:.6f}`)\n"
        md += f"- **Lowest mean in local 6-sector table:** `{bot_sec['sector']}` (`{bot_sec['mean']:.6f}`)\n"
        md += f"- **Mean spread across 6 local sectors (`max - min`):** `{gap_all:.6f}`\n"
    md += "- **Limitations:** Some sector names in `q1_q4_unified_report.txt` show encoding artifacts (`?` / `Unknown_Sector`), and `q6_sector_dispersion.csv` groups technology under `Tech` rather than a separate `Semiconductors` row.\n"

    with open(os.path.join(outdir, "Q2_DEFINITION_AND_REPORT.md"), "w", encoding="utf-8") as f:
        f.write(md)

    w = max(920, 140 + len(analysis_rows) * 125)
    h = 440
    base_y = 225
    svg_parts = []
    max_abs = max(abs(x["mean"]) for x in analysis_rows) or 1e-6
    for idx, r in enumerate(analysis_rows):
        x = 90 + idx * 120
        bh = int((abs(r["mean"]) / max_abs) * 125)
        y = base_y - bh if r["mean"] >= 0 else base_y
        is_focus = "semiconductor" in r["sector"].lower()
        col = "#d95f02" if is_focus else ("#1f77b4" if r["mean"] >= 0 else "#d62728")
        lbl = r["sector"].replace("&", "&amp;").replace("<", "&lt;")[:24]
        svg_parts.append(
            f'<rect x="{x}" y="{y}" width="80" height="{max(4, bh)}" fill="{col}" rx="3"/>'
            f'<text x="{x + 40}" y="382" font-size="10" text-anchor="middle" fill="#222">{lbl}</text>'
            f'<text x="{x + 40}" y="{y - 8 if r["mean"] >= 0 else y + bh + 15}" font-size="10" text-anchor="middle" fill="#222">{r["mean"]:.5f}</text>'
        )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">'
        f'<rect width="100%" height="100%" fill="#ffffff"/>'
        f'<text x="80" y="34" font-size="16" font-weight="bold" fill="#111">Q2: Sector Return Dispersion Widened (+0.002396) | Semiconductors Included</text>'
        f'<text x="80" y="56" font-size="12" fill="#444">Early std: 0.010402 -&gt; Late std: 0.012798 | Focus: Semiconductors (167 / 4,836 companies)</text>'
        f'<line x1="70" y1="{base_y}" x2="{w - 50}" y2="{base_y}" stroke="#666" stroke-width="1.2"/>'
        + "".join(svg_parts)
        + "</svg>"
    )
    with open(os.path.join(outdir, "q2_sector_return_gap.svg"), "w", encoding="utf-8") as f:
        f.write(svg)

    print("Eski Q2 tozalandi, yangi Q2 yaratildi (Semiconductors kiritildi). Sektorlar:", len(analysis_rows))
    push_to_github("Reset Q2 and rebuild full analysis with widened dispersion (+0.002396) and Semiconductors")


if __name__ == "__main__":
    main()
