import csv
import json
import math
import os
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


def resolve_q3_dir() -> str:
    for entry in sorted(os.listdir(_ROOT)):
        full = os.path.join(_ROOT, entry)
        if os.path.isdir(full) and entry.lower().startswith("q3_"):
            return full
    target = os.path.join(_ROOT, "q3_dispersion_and_valuation")
    os.makedirs(target, exist_ok=True)
    return target


def main() -> None:
    semi_count, total_catalog = load_167_scope()
    share_pct = round((semi_count / total_catalog) * 100, 4) if total_catalog else 0.0

    q5_9_sum = parse_summary_csv(os.path.join(TR_DIR, "q5_9_numeric_summary.csv"))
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

    # Clean Q3 relationships without any top30 sector move columns
    relationships = [
        pair_from_summary("close", "market_cap_b"),
        pair_from_summary("close", "pe_ratio"),
        pair_from_summary("market_cap_b", "pe_ratio"),
        pair_from_rows(q8_rows, "close", "market_cap_b"),
        pair_from_rows(q8_rows, "close", "pe_ratio"),
        pair_from_rows(q8_rows, "close", "roe_pct"),
    ]

    q3_dir = resolve_q3_dir()
    out_sub = os.path.join(q3_dir, "outputs")
    os.makedirs(out_sub, exist_ok=True)

    payload = {
        "question_id": "Q3",
        "title": "Q3: Price, Market Cap, Valuation (PE Ratio) & Profitability (ROE) Structure",
        "status": "q3_cleaned_without_top30",
        "scope": {
            "focus_sector": FOCUS_SECTOR,
            "semiconductor_firms": semi_count,
            "total_catalog_companies": total_catalog,
            "share_pct": share_pct,
        },
        "empirical_relationships": relationships,
    }

    with open(os.path.join(out_sub, "q3_numeric_results.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    with open(os.path.join(out_sub, "q3_correlations_ols.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["pair", "n", "pearson_r", "r2", "slope", "intercept"])
        w.writeheader()
        w.writerows(relationships)

    valid_rels = [r for r in relationships if r["pearson_r"] is not None]
    write_bar_svg(
        os.path.join(out_sub, "q3_chart.svg"),
        "Q3 Empirical Correlation Profile (Pearson r, Top-30 Removed)",
        f"167 Semiconductor Scope ({semi_count}/{total_catalog} firms)",
        [(r["pair"], r["pearson_r"]) for r in valid_rels],
    )

    md_lines = [
        "# Q3: Price, Market Cap, Valuation (PE Ratio) & Profitability (ROE) Structure",
        "",
        f"- **Scope:** {semi_count} Semiconductor firms out of {total_catalog} total companies ({share_pct}%)",
        "- **Note:** Unrelated `top30` sector-move columns were removed from Q3.",
        "",
        "## Numeric Relationships (Pearson r & OLS)",
    ]
    for rel in relationships:
        md_lines.append(
            f"- **{rel['pair']}**: n={rel['n']}, r={rel['pearson_r']}, R²={rel['r2']}, slope={rel['slope']}, intercept={rel['intercept']}"
        )
    with open(os.path.join(out_sub, "q3_report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines) + "\n")

    print("Updated Q3 without top30 columns inside:", os.path.relpath(out_sub, _ROOT))
    for rel in relationships:
        print(f"  {rel['pair']}: n={rel['n']}, r={rel['pearson_r']}, r2={rel['r2']}, slope={rel['slope']}, intercept={rel['intercept']}")

    push_to_github("Remove unrelated top30 metrics from Q3 and recompute Q3 numeric results")


if __name__ == "__main__":
    main()
