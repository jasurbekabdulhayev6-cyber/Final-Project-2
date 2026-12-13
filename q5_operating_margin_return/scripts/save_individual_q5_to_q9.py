import csv
import glob
import json
import math
import os
import shutil
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

TR_DIR = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT"
COMP_CSV = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\all_kompany_information_codes\all_kompany_information_codes.csv"
FOCUS_SECTOR = "Semiconductors and semiconductor equipment"


def to_float(val: object) -> float | None:
    if val is None or isinstance(val, bool):
        return None
    s = str(val).strip().replace(",", "").replace("%", "")
    if not s or s.lower() in ("nan", "null", "none", "inf", "-inf", "na", "n/a"):
        return None
    try:
        x = float(s)
        return x if math.isfinite(x) else None
    except ValueError:
        return None


def pearson_and_ols(xs: list[float], ys: list[float]) -> dict:
    n = min(len(xs), len(ys))
    xs, ys = xs[:n], ys[:n]
    if n < 3:
        return {"n": n, "pearson_r": None, "r2": None, "slope": None, "intercept": None}
    mx, my = sum(xs) / n, sum(ys) / n
    s_xx = sum((x - mx) ** 2 for x in xs)
    s_yy = sum((y - my) ** 2 for y in ys)
    s_xy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if s_xx <= 1e-15 or s_yy <= 1e-15:
        return {"n": n, "pearson_r": None, "r2": None, "slope": None, "intercept": None}
    r = s_xy / math.sqrt(s_xx * s_yy)
    slope = s_xy / s_xx
    intercept = my - slope * mx
    return {
        "n": n,
        "pearson_r": round(r, 6),
        "r2": round(r * r, 6),
        "slope": round(slope, 6),
        "intercept": round(intercept, 6),
    }


def load_167_scope() -> tuple[int, int]:
    semi, total = 0, 0
    if os.path.exists(COMP_CSV):
        with open(COMP_CSV, encoding="utf-8-sig", errors="replace") as f:
            for row in csv.DictReader(f):
                total += 1
                if FOCUS_SECTOR.lower() in (row.get("sector_en") or "").strip().lower():
                    semi += 1
    return semi, total


def parse_summary_csv(path: str) -> dict[str, dict[str, float]]:
    out = {}
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        reader = csv.DictReader(f)
        fns = reader.fieldnames or []
        label_col = fns[0] if fns else ""
        for row in reader:
            name = (row.get(label_col) or "").strip()
            if not name:
                continue
            vals = {}
            for k, v in row.items():
                if k == label_col:
                    continue
                fv = to_float(v)
                if fv is not None:
                    vals[k.strip()] = fv
            if vals:
                out[name] = vals
    return out


def read_rows(path: str) -> list[dict]:
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        return list(csv.DictReader(f))


def write_bar_svg(svg_path: str, title: str, subtitle: str, items: list[tuple[str, float]]) -> None:
    w, h = 880, 420
    pad_l, pad_r, pad_t, pad_b = 70, 40, 80, 90
    plot_w = w - pad_l - pad_r
    plot_h = h - pad_t - pad_b
    vals = [v for _, v in items] or [0.0]
    vmin = min(0.0, min(vals))
    vmax = max(0.0, max(vals))
    if abs(vmax - vmin) < 1e-9:
        vmax = vmin + 1.0
    zero_y = pad_t + plot_h * (vmax / (vmax - vmin))

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{pad_l}" y="34" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">{title}</text>',
        f'<text x="{pad_l}" y="56" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">{subtitle}</text>',
        f'<line x1="{pad_l}" y1="{zero_y:.1f}" x2="{w - pad_r}" y2="{zero_y:.1f}" stroke="#6b7280" stroke-width="1.5"/>',
    ]

    n = max(1, len(items))
    slot_w = plot_w / n
    bar_w = min(72.0, slot_w * 0.58)
    palette = ["#2563eb", "#0d9488", "#d97706", "#7c3aed", "#dc2626", "#059669"]

    for idx, (label, val) in enumerate(items):
        cx = pad_l + slot_w * (idx + 0.5)
        bx = cx - bar_w / 2
        val_y = pad_t + plot_h * ((vmax - val) / (vmax - vmin))
        by = min(zero_y, val_y)
        bh = max(2.0, abs(val_y - zero_y))
        color = palette[idx % len(palette)]
        lines.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" rx="4" fill="{color}"/>')
        lbl_y = by - 6 if val >= 0 else by + bh + 14
        lines.append(
            f'<text x="{cx:.1f}" y="{lbl_y:.1f}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">{val:.4f}</text>'
        )
        short_lbl = label if len(label) <= 20 else label[:19] + "…"
        lines.append(
            f'<text x="{cx:.1f}" y="{h - pad_b + 22}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#1f2937">{short_lbl}</text>'
        )

    lines.append("</svg>")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def resolve_question_dir(q_num: int, default_name: str) -> str:
    prefix = f"q{q_num}_"
    for entry in sorted(os.listdir(_ROOT)):
        full = os.path.join(_ROOT, entry)
        if os.path.isdir(full) and entry.lower().startswith(prefix):
            return full
    target = os.path.join(_ROOT, default_name)
    os.makedirs(target, exist_ok=True)
    return target


def clean_old_question_files(q_dir: str, q_num: int) -> None:
    # Remove any old combined q5_q9 artifacts if present inside q_dir
    for bad in ("q5_q9_complete",):
        bad_p = os.path.join(q_dir, "outputs", bad)
        if os.path.exists(bad_p):
            shutil.rmtree(bad_p, ignore_errors=True)

    # Remove previous output files in q_dir and q_dir/outputs so fresh individual files replace them
    for folder in (q_dir, os.path.join(q_dir, "outputs")):
        if not os.path.isdir(folder):
            continue
        for fn in os.listdir(folder):
            fp = os.path.join(folder, fn)
            if os.path.isfile(fp) and fn.lower().endswith((".json", ".csv", ".md", ".svg", ".png", ".txt")):
                os.remove(fp)


def main() -> None:
    # 1. Remove combined q5_q9 folder created earlier
    old_combined = os.path.join(_ROOT, "q9_integrated_analysis", "outputs", "q5_q9_complete")
    if os.path.exists(old_combined):
        shutil.rmtree(old_combined, ignore_errors=True)
        print("Removed old combined directory:", old_combined)

    semi_count, total_catalog = load_167_scope()
    q5_9_sum = parse_summary_csv(os.path.join(TR_DIR, "q5_9_numeric_summary.csv"))
    q6_rows = read_rows(os.path.join(TR_DIR, "q6_sector_dispersion.csv"))
    q7_rows = read_rows(os.path.join(TR_DIR, "q7_correlation_matrix.csv"))
    q8_rows = read_rows(os.path.join(TR_DIR, "q8_volume_spikes_top95.csv"))

    stat_keys = ["mean", "std", "min", "25%", "50%", "75%", "max"]

    def pair_from_summary(m1: str, m2: str) -> dict:
        xs, ys = [], []
        for sk in stat_keys:
            v1 = (q5_9_sum.get(m1) or {}).get(sk)
            v2 = (q5_9_sum.get(m2) or {}).get(sk)
            if v1 is not None and v2 is not None:
                xs.append(v1)
                ys.append(v2)
        return {"pair": f"{m1} vs {m2}", **pearson_and_ols(xs, ys)}

    def pair_from_rows(rows: list[dict], c1: str, c2: str) -> dict:
        xs, ys = [], []
        for r in rows:
            v1, v2 = to_float(r.get(c1)), to_float(r.get(c2))
            if v1 is not None and v2 is not None:
                xs.append(v1)
                ys.append(v2)
        return {"pair": f"{c1} vs {c2}", **pearson_and_ols(xs, ys)}

    questions_spec = {
        5: {
            "default_dir": "q5_profitability_valuation",
            "prefix": "q5",
            "title": "Q5: Profitability (ROE) vs Valuation (PE Ratio), Price (Close) & Market Cap",
            "metrics_summary": {k: q5_9_sum.get(k) for k in ("roe_pct", "pe_ratio", "close", "market_cap_b") if k in q5_9_sum},
            "relationships": [
                pair_from_summary("roe_pct", "pe_ratio"),
                pair_from_summary("roe_pct", "close"),
                pair_from_summary("market_cap_b", "roe_pct"),
                pair_from_rows(q8_rows, "close", "roe_pct"),
            ],
        },
        6: {
            "default_dir": "q6_earnings_reaction",
            "prefix": "q6",
            "title": "Q6: Sector Dispersion (Mean vs Std) & Return Volatility Dynamics",
            "metrics_summary": {k: q5_9_sum.get(k) for k in ("daily_return", "close") if k in q5_9_sum},
            "relationships": [
                pair_from_rows(q6_rows, "mean", "std"),
                pair_from_summary("daily_return", "close"),
                pair_from_summary("daily_return", "roe_pct"),
            ],
        },
        7: {
            "default_dir": "q7_estimate_errors",
            "prefix": "q7",
            "title": "Q7: Daily Return vs PE Ratio, ROE & Market Cap Correlation Matrix",
            "metrics_summary": {k: q5_9_sum.get(k) for k in ("daily_return", "pe_ratio", "roe_pct", "market_cap_b") if k in q5_9_sum},
            "relationships": [
                pair_from_rows(q7_rows, "daily_return", "pe_ratio"),
                pair_from_rows(q7_rows, "daily_return", "roe_pct"),
                pair_from_rows(q7_rows, "daily_return", "market_cap_b"),
                pair_from_rows(q7_rows, "roe_pct", "pe_ratio"),
            ],
        },
        8: {
            "default_dir": "q8_debt_volatility",
            "prefix": "q8",
            "title": "Q8: Volume Spikes (Top 95%, n=100) vs Return, Price, Market Cap & Valuation",
            "metrics_summary": {k: q5_9_sum.get(k) for k in ("volume", "daily_return", "market_cap_b", "close") if k in q5_9_sum},
            "relationships": [
                pair_from_rows(q8_rows, "daily_return", "market_cap_b"),
                pair_from_rows(q8_rows, "daily_return", "volume"),
                pair_from_rows(q8_rows, "close", "daily_return"),
                pair_from_rows(q8_rows, "close", "pe_ratio"),
                pair_from_summary("market_cap_b", "volume"),
            ],
        },
        9: {
            "default_dir": "q9_integrated_analysis",
            "prefix": "q9",
            "title": "Q9: Integrated 167 Semiconductor Firms — Size, Profitability, Valuation & Volatility",
            "metrics_summary": q5_9_sum,
            "relationships": [
                pair_from_summary("close", "market_cap_b"),
                pair_from_summary("market_cap_b", "pe_ratio"),
                pair_from_summary("roe_pct", "pe_ratio"),
                pair_from_summary("daily_return", "market_cap_b"),
                pair_from_summary("daily_return", "pe_ratio"),
                pair_from_rows(q8_rows, "close", "roe_pct"),
            ],
        },
    }

    for q_num, spec in questions_spec.items():
        q_dir = resolve_question_dir(q_num, spec["default_dir"])
        clean_old_question_files(q_dir, q_num)
        out_sub = os.path.join(q_dir, "outputs")
        os.makedirs(out_sub, exist_ok=True)
        pfx = spec["prefix"]

        payload = {
            "question_id": pfx.upper(),
            "title": spec["title"],
            "status": f"{pfx}_individual_numeric_analysis_completed",
            "scope": {
                "focus_sector": FOCUS_SECTOR,
                "semiconductor_firms": semi_count,
                "total_catalog_companies": total_catalog,
                "share_pct": round((semi_count / total_catalog) * 100, 4) if total_catalog else 0.0,
            },
            "metrics_summary": spec["metrics_summary"],
            "empirical_relationships": spec["relationships"],
        }

        json_path = os.path.join(out_sub, f"{pfx}_numeric_results.json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)

        csv_path = os.path.join(out_sub, f"{pfx}_correlations_ols.csv")
        with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=["pair", "n", "pearson_r", "r2", "slope", "intercept"])
            w.writeheader()
            w.writerows(spec["relationships"])

        valid_rels = [r for r in spec["relationships"] if r["pearson_r"] is not None]
        svg_path = os.path.join(out_sub, f"{pfx}_chart.svg")
        write_bar_svg(
            svg_path,
            f"{pfx.upper()} Empirical Correlation Chart (Pearson r)",
            f"167 Semiconductor Scope ({semi_count}/{total_catalog} firms)",
            [(r["pair"], r["pearson_r"]) for r in valid_rels],
        )

        md_path = os.path.join(out_sub, f"{pfx}_report.md")
        md_lines = [
            f"# {spec['title']}",
            "",
            f"- **Scope:** {semi_count} Semiconductor firms out of {total_catalog} total companies ({payload['scope']['share_pct']}%)",
            "",
            "## Numeric Relationships (Pearson r & OLS)",
        ]
        for rel in spec["relationships"]:
            md_lines.append(
                f"- **{rel['pair']}**: n={rel['n']}, r={rel['pearson_r']}, R²={rel['r2']}, slope={rel['slope']}, intercept={rel['intercept']}"
            )
        with open(md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(md_lines) + "\n")

        print(f"Saved individual {pfx.upper()} files inside: {os.path.relpath(out_sub, _ROOT)}")

    push_to_github("Replace combined Q5-Q9 with individual Q5, Q6, Q7, Q8, Q9 files and charts")


if __name__ == "__main__":
    main()
