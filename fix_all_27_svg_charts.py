import csv
import json
import math
import os
import sys
import xml.sax.saxutils as saxutils

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

DEFAULT_Q_DIRS = {
    1: "q1_ranking_newcomers",
    2: "q2_momentum_capital_flow",
    3: "q3_dispersion_and_valuation",
    4: "q4_data_quality_coverage",
    5: "q5_profitability_valuation",
    6: "q6_earnings_reaction",
    7: "q7_estimate_errors",
    8: "q8_debt_volatility",
    9: "q9_integrated_analysis",
}

COLOR_LEGEND = [
    ("#1d4ed8", "Strong Positive (r >= 0.70)"),
    ("#0d9488", "Moderate/Weak Positive (0 < r < 0.70)"),
    ("#d97706", "Weak/Moderate Negative (-0.70 < r < 0)"),
    ("#dc2626", "Strong Negative (r <= -0.70)"),
    ("#6d28d9", "Adjusted R2 / Spearman Rho"),
]


def get_q_dir(q_num: int) -> str:
    prefix = f"q{q_num}_"
    for entry in sorted(os.listdir(_ROOT)):
        full = os.path.join(_ROOT, entry)
        if os.path.isdir(full) and entry.lower().startswith(prefix):
            return full
    target = os.path.join(_ROOT, DEFAULT_Q_DIRS[q_num])
    os.makedirs(target, exist_ok=True)
    return target


def pick_color(val: float, mode: str = "corr") -> str:
    if mode != "corr":
        return "#6d28d9"
    if val >= 0.70:
        return "#1d4ed8"
    if val > 0:
        return "#0d9488"
    if val <= -0.70:
        return "#dc2626"
    return "#d97706"


def write_clean_svg(
    svg_path: str,
    title: str,
    subtitle: str,
    items: list[tuple[str, float]],
    value_label: str,
    mode: str = "corr",
) -> None:
    esc = saxutils.escape
    n = max(1, len(items))
    w = max(1120, 220 + n * 240)
    h = 560
    pad_l, pad_r, pad_t, pad_b = 90, 55, 84, 175
    plot_w = w - pad_l - pad_r
    plot_h = h - pad_t - pad_b

    vals = [v for _, v in items] if items else [0.0]
    vmin = min(0.0, min(vals))
    vmax = max(0.0, max(vals))
    if abs(vmax - vmin) < 1e-9:
        vmax = vmin + 1.0
    span = vmax - vmin
    zero_y = pad_t + plot_h * (vmax / span)

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="{pad_l}" y="32" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">{esc(title)}</text>',
        f'<text x="{pad_l}" y="54" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">{esc(subtitle)} | Metric: {esc(value_label)}</text>',
    ]

    for t_idx in range(5):
        frac = t_idx / 4.0
        t_val = vmax - frac * span
        ty = pad_t + frac * plot_h
        out.append(f'<line x1="{pad_l}" y1="{ty:.1f}" x2="{w - pad_r}" y2="{ty:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        out.append(
            f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#374151">{t_val:.3f}</text>'
        )

    out.append(f'<line x1="{pad_l}" y1="{zero_y:.1f}" x2="{w - pad_r}" y2="{zero_y:.1f}" stroke="#374151" stroke-width="1.5"/>')

    slot_w = plot_w / n
    bar_w = min(76.0, slot_w * 0.46)
    max_bottom_y = h - pad_b - 6.0

    for idx, (label, val) in enumerate(items):
        cx = pad_l + slot_w * (idx + 0.5)
        bx = cx - bar_w / 2.0
        val_y = pad_t + plot_h * ((vmax - val) / span)
        by = min(zero_y, val_y)
        bh = max(3.0, abs(val_y - zero_y))
        if by + bh > max_bottom_y:
            bh = max(3.0, max_bottom_y - by)
        col = pick_color(val, mode=mode)

        out.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" rx="4" fill="{col}"/>')

        if val >= 0:
            num_y = max(pad_t + 14.0, by - 8.0)
        else:
            num_y = min(max_bottom_y, by + bh + 14.0)

        out.append(
            f'<text x="{cx:.1f}" y="{num_y:.1f}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">{val:.4f}</text>'
        )

        if " vs " in label:
            parts = label.split(" vs ", 1)
            l1, l2 = esc(parts[0] + " vs"), esc(parts[1])
            out.append(
                f'<text x="{cx:.1f}" y="{h - pad_b + 22}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#111827">{l1}</text>'
            )
            out.append(
                f'<text x="{cx:.1f}" y="{h - pad_b + 38}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#1f2937">{l2}</text>'
            )
        else:
            out.append(
                f'<text x="{cx:.1f}" y="{h - pad_b + 26}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#1f2937">{esc(label)}</text>'
            )

    leg_y = h - 38
    leg_x = pad_l
    for swatch, desc in COLOR_LEGEND:
        out.append(f'<rect x="{leg_x}" y="{leg_y - 10}" width="13" height="13" rx="2" fill="{swatch}"/>')
        out.append(
            f'<text x="{leg_x + 18}" y="{leg_y + 1}" font-family="Arial, sans-serif" font-size="11" fill="#111827">{esc(desc)}</text>'
        )
        leg_x += len(desc) * 6.8 + 38

    out.append("</svg>")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def main() -> None:
    regenerated = 0
    for q_num in range(1, 10):
        out_sub = os.path.join(get_q_dir(q_num), "outputs")
        pfx = f"q{q_num}"
        json_p = os.path.join(out_sub, f"{pfx}_econometric_results.json")
        if not os.path.exists(json_p):
            continue
        with open(json_p, encoding="utf-8") as f:
            jobj = json.load(f)
        title = jobj.get("title", f"Q{q_num}")
        rels = jobj.get("regression_and_correlation_results") or []

        write_clean_svg(
            os.path.join(out_sub, f"{pfx}_chart_1_pearson_r.svg"),
            f"{pfx.upper()} - Pearson Linear Correlation (N=167)",
            title,
            [(r["pair"], float(r["pearson_r"])) for r in rels if r.get("pearson_r") is not None],
            value_label="Pearson r (N=167)",
            mode="corr",
        )
        write_clean_svg(
            os.path.join(out_sub, f"{pfx}_chart_2_spearman_rho.svg"),
            f"{pfx.upper()} - Spearman Rank Correlation (N=167)",
            title,
            [(r["pair"], float(r["spearman_rho"])) for r in rels if r.get("spearman_rho") is not None],
            value_label="Spearman rho (N=167)",
            mode="metric",
        )
        write_clean_svg(
            os.path.join(out_sub, f"{pfx}_chart_3_adj_r2.svg"),
            f"{pfx.upper()} - Adjusted R-Squared Explained Variance (N=167)",
            title,
            [(r["pair"], float(r["adj_r2"])) for r in rels if r.get("adj_r2") is not None],
            value_label="Adjusted R2 (N=167)",
            mode="metric",
        )
        regenerated += 3

    print(f"Regenerated {regenerated} clean SVG charts across Q1-Q9.")
    push_to_github("Fix SVG pixel dimensions and label spacing across all 27 Q1-Q9 charts")


if __name__ == "__main__":
    main()
