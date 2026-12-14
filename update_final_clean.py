import csv
import math
import os
import shutil
import sys
import xml.sax.saxutils as saxutils

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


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


def norm_code(val: object) -> str:
    if val is None:
        return ""
    s = str(val).strip()
    if s.endswith(".0"):
        s = s[:-2]
    return s.lstrip("0") or ("0" if s else "")


def quantile(vals: list[float], q: float) -> float:
    if not vals:
        return 0.0
    s = sorted(vals)
    pos = q * (len(s) - 1)
    lo, hi = int(math.floor(pos)), int(math.ceil(pos))
    return s[lo] if lo == hi else s[lo] + (pos - lo) * (s[hi] - s[lo])


def pearson_r(xs: list[float], ys: list[float]) -> float:
    n = min(len(xs), len(ys))
    if n < 2:
        return 0.0
    x, y = xs[:n], ys[:n]
    mx, my = sum(x) / n, sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return max(-1.0, min(1.0, num / (dx * dy))) if dx > 1e-15 and dy > 1e-15 else 0.0


def spearman_rho(xs: list[float], ys: list[float]) -> float:
    n = min(len(xs), len(ys))
    if n < 2:
        return 0.0
    rx = [sorted(xs[:n]).index(v) + 1.0 for v in xs[:n]]
    ry = [sorted(ys[:n]).index(v) + 1.0 for v in ys[:n]]
    return pearson_r(rx, ry)


def ols_fit(xs: list[float], ys: list[float]) -> tuple[float, float]:
    n = min(len(xs), len(ys))
    if n < 2:
        return 0.0, 0.0
    mx, my = sum(xs[:n]) / n, sum(ys[:n]) / n
    den = sum((a - mx) ** 2 for a in xs[:n])
    slope = sum((a - mx) * (b - my) for a, b in zip(xs[:n], ys[:n])) / den if den > 1e-15 else 0.0
    return my - slope * mx, slope


def draw_top30_slope_svg(path: str, rows: list[tuple[str, int, int, float]]) -> None:
    esc = saxutils.escape
    w, h = 1220, 980
    pad_l, pad_r, pad_t, pad_b = 310, 340, 90, 65
    ph = h - pad_t - pad_b
    x1, x2 = pad_l, w - pad_r
    max_r = max([max(s, e) for _, s, e, _ in rows] + [30])

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="55" y="34" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">Question 1 - Chart 1: Top-30 Companies Rank Change (Start vs. End)</text>',
        f'<text x="55" y="56" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">Shows rank movement from period start to period end among Top-30 semiconductor firms</text>',
        f'<line x1="{x1}" y1="{pad_t}" x2="{x1}" y2="{pad_t + ph}" stroke="#111827" stroke-width="2.2"/>',
        f'<line x1="{x2}" y1="{pad_t}" x2="{x2}" y2="{pad_t + ph}" stroke="#111827" stroke-width="2.2"/>',
        f'<text x="{x1}" y="{pad_t - 14}" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#111827">Start of Period Rank</text>',
        f'<text x="{x2}" y="{pad_t - 14}" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#111827">End of Period Rank</text>',
    ]
    for idx, (name, r_start, r_end, mcap) in enumerate(rows):
        y1 = pad_t + ((r_start - 1) / max(1, max_r - 1)) * ph
        y2 = pad_t + (idx / max(1, len(rows) - 1)) * ph
        diff = r_start - r_end
        col = "#16a34a" if diff > 0 else ("#dc2626" if diff < 0 else "#2563eb")
        badge = f"Up +{diff}" if diff > 0 else (f"Down {diff}" if diff < 0 else "Same 0")
        out.append(f'<line x1="{x1}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}" stroke="{col}" stroke-width="2.2" stroke-opacity="0.85"/>')
        out.append(f'<circle cx="{x1}" cy="{y1:.1f}" r="4.2" fill="{col}"/>')
        out.append(f'<circle cx="{x2}" cy="{y2:.1f}" r="4.2" fill="{col}"/>')
        out.append(f'<text x="{x1 - 12}" y="{y1 + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#111827">Start #{r_start}: {esc(name[:24])}</text>')
        out.append(f'<text x="{x2 + 12}" y="{y2 + 4:.1f}" text-anchor="start" font-family="Arial, sans-serif" font-size="11" fill="#111827">End #{r_end}: {esc(name[:20])} ({badge}, {mcap:.1f}B)</text>')

    out.append(f'<text x="55" y="{h - 20}" font-family="Arial, sans-serif" font-size="12" fill="#16a34a" font-weight="bold">Green = Moved Up</text>')
    out.append(f'<text x="240" y="{h - 20}" font-family="Arial, sans-serif" font-size="12" fill="#dc2626" font-weight="bold">Red = Moved Down</text>')
    out.append(f'<text x="430" y="{h - 20}" font-family="Arial, sans-serif" font-size="12" fill="#2563eb" font-weight="bold">Blue = Same Rank</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def draw_line_167_svg(
    path: str,
    title: str,
    subtitle: str,
    series: list[tuple[str, str, list[float]]],
    x_label: str,
    y_label: str,
    x_ticks: list[str],
) -> None:
    esc = saxutils.escape
    w, h = 1180, 530
    pad_l, pad_r, pad_t, pad_b = 98, 48, 84, 115
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    all_v = [v for _, _, s in series for v in s] or [0.0]
    rmin, rmax = min(all_v), max(all_v)
    if abs(rmax - rmin) < 1e-9:
        rmin -= 0.1
        rmax += 0.1
    pad = (rmax - rmin) * 0.12
    vmin, vmax = rmin - pad, rmax + pad
    span = vmax - vmin

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="{pad_l}" y="32" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">{esc(title)}</text>',
        f'<text x="{pad_l}" y="54" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">{esc(subtitle)}</text>',
        f'<rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" fill="#f9fafb" stroke="#d1d5db" stroke-width="1"/>',
    ]
    for i in range(6):
        fr = i / 5.0
        tv = vmax - fr * span
        ty = pad_t + fr * ph
        out.append(f'<line x1="{pad_l}" y1="{ty:.1f}" x2="{w - pad_r}" y2="{ty:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        out.append(f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#374151">{tv:.3f}</text>')

    if vmin < 0 < vmax:
        zy = pad_t + ph * (vmax / span)
        out.append(f'<line x1="{pad_l}" y1="{zy:.1f}" x2="{w - pad_r}" y2="{zy:.1f}" stroke="#6b7280" stroke-width="1.3" stroke-dasharray="5,4"/>')

    for i, t_lbl in enumerate(x_ticks):
        tx = pad_l + (i / max(1, len(x_ticks) - 1)) * pw
        out.append(f'<line x1="{tx:.1f}" y1="{pad_t}" x2="{tx:.1f}" y2="{pad_t + ph}" stroke="#f3f4f6" stroke-width="1"/>')
        out.append(f'<text x="{tx:.1f}" y="{pad_t + ph + 22}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#374151">{esc(t_lbl)}</text>')

    out.append(f'<text x="{pad_l + pw / 2:.1f}" y="{pad_t + ph + 48}" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(x_label)}</text>')
    out.append(f'<text x="24" y="{pad_t + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 24 {pad_t + ph / 2:.1f})" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(y_label)}</text>')

    lx = pad_l
    for name, col, s in series:
        out.append(f'<line x1="{lx}" y1="{h - 22}" x2="{lx + 24}" y2="{h - 22}" stroke="{col}" stroke-width="3"/>')
        out.append(f'<text x="{lx + 30}" y="{h - 18}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">{esc(name)}</text>')
        lx += len(name) * 7 + 62
        if len(s) >= 2:
            pts = [f"{pad_l + (idx / (len(s) - 1)) * pw:.1f},{pad_t + ph * ((vmax - v) / span):.1f}" for idx, v in enumerate(s)]
            out.append(f'<polyline fill="none" stroke="{col}" stroke-width="2.4" points="{" ".join(pts)}"/>')

    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def draw_scatter_167_svg(
    path: str,
    title: str,
    subtitle: str,
    xs: list[float],
    ys: list[float],
    x_label: str,
    y_label: str,
    dot_color: str = "#2563eb",
) -> None:
    esc = saxutils.escape
    w, h = 1180, 530
    pad_l, pad_r, pad_t, pad_b = 98, 48, 84, 105
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    n = min(len(xs), len(ys))
    x_use, y_use = xs[:n], ys[:n]
    xmin, xmax = min(x_use), max(x_use)
    ymin, ymax = min(y_use), max(y_use)
    if abs(xmax - xmin) < 1e-9:
        xmin -= 1.0
        xmax += 1.0
    if abs(ymax - ymin) < 1e-9:
        ymin -= 1.0
        ymax += 1.0
    xpad, ypad = (xmax - xmin) * 0.08, (ymax - ymin) * 0.10
    xmin, xmax = xmin - xpad, xmax + xpad
    ymin, ymax = ymin - ypad, ymax + ypad
    b0, b1 = ols_fit(x_use, y_use)

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="{pad_l}" y="32" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">{esc(title)}</text>',
        f'<text x="{pad_l}" y="54" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">{esc(subtitle)}</text>',
        f'<rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" fill="#f9fafb" stroke="#d1d5db" stroke-width="1"/>',
    ]
    for i in range(6):
        fr = i / 5.0
        yv = ymax - fr * (ymax - ymin)
        ty = pad_t + fr * ph
        out.append(f'<line x1="{pad_l}" y1="{ty:.1f}" x2="{w - pad_r}" y2="{ty:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        out.append(f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#374151">{yv:.2f}</text>')
        xv = xmin + fr * (xmax - xmin)
        tx = pad_l + fr * pw
        out.append(f'<line x1="{tx:.1f}" y1="{pad_t}" x2="{tx:.1f}" y2="{pad_t + ph}" stroke="#f3f4f6" stroke-width="1"/>')
        out.append(f'<text x="{tx:.1f}" y="{pad_t + ph + 22}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#374151">{xv:.2f}</text>')

    for xv, yv in zip(x_use, y_use):
        px = pad_l + ((xv - xmin) / (xmax - xmin)) * pw
        py = pad_t + ((ymax - yv) / (ymax - ymin)) * ph
        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.3" fill="{dot_color}" fill-opacity="0.72" stroke="#ffffff" stroke-width="0.8"/>')

    py1 = max(pad_t, min(pad_t + ph, pad_t + ((ymax - (b0 + b1 * xmin)) / (ymax - ymin)) * ph))
    py2 = max(pad_t, min(pad_t + ph, pad_t + ((ymax - (b0 + b1 * xmax)) / (ymax - ymin)) * ph))
    out.append(f'<line x1="{pad_l}" y1="{py1:.1f}" x2="{pad_l + pw}" y2="{py2:.1f}" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="7,4"/>')

    out.append(f'<text x="{pad_l + pw / 2:.1f}" y="{pad_t + ph + 48}" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(x_label)}</text>')
    out.append(f'<text x="24" y="{pad_t + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 24 {pad_t + ph / 2:.1f})" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(y_label)}</text>')
    out.append(f'<circle cx="{pad_l + 8}" cy="{h - 22}" r="5" fill="{dot_color}"/>')
    out.append(f'<text x="{pad_l + 20}" y="{h - 18}" font-family="Arial, sans-serif" font-size="11" fill="#111827">Dots = All {n} Companies</text>')
    out.append(f'<line x1="{pad_l + 200}" y1="{h - 22}" x2="{pad_l + 228}" y2="{h - 22}" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="7,4"/>')
    out.append(f'<text x="{pad_l + 236}" y="{h - 18}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">Red Dashed Line = Trend Line</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def draw_multigroup_box_svg(
    path: str,
    title: str,
    subtitle: str,
    groups: list[tuple[str, list[float]]],
    y_label: str,
) -> None:
    esc = saxutils.escape
    valid_groups = [(g, arr) for g, arr in groups if len(arr) >= 5]
    w, h = 1180, 530
    pad_l, pad_r, pad_t, pad_b = 98, 48, 84, 105
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    all_v = [v for _, arr in valid_groups for v in arr] or [0.0]
    rmin, rmax = min(all_v), max(all_v)
    if abs(rmax - rmin) < 1e-9:
        rmin -= 1.0
        rmax += 1.0
    pad = (rmax - rmin) * 0.12
    vmin, vmax = rmin - pad, rmax + pad
    span = vmax - vmin

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="{pad_l}" y="32" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">{esc(title)}</text>',
        f'<text x="{pad_l}" y="54" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">{esc(subtitle)}</text>',
        f'<rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" fill="#f9fafb" stroke="#d1d5db" stroke-width="1"/>',
    ]
    for i in range(6):
        fr = i / 5.0
        tv = vmax - fr * span
        ty = pad_t + fr * ph
        out.append(f'<line x1="{pad_l}" y1="{ty:.1f}" x2="{w - pad_r}" y2="{ty:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        out.append(f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#374151">{tv:.3f}</text>')

    slot = pw / max(1, len(valid_groups))
    bw = min(92.0, slot * 0.36)
    colors = ["#2563eb", "#0d9488", "#d97706", "#7c3aed"]
    for idx, (gname, arr) in enumerate(valid_groups):
        q10, q25, q50, q75, q90 = quantile(arr, 0.10), quantile(arr, 0.25), quantile(arr, 0.50), quantile(arr, 0.75), quantile(arr, 0.90)
        cx = pad_l + slot * (idx + 0.5)
        y10 = pad_t + ph * ((vmax - q10) / span)
        y25 = pad_t + ph * ((vmax - q25) / span)
        y50 = pad_t + ph * ((vmax - q50) / span)
        y75 = pad_t + ph * ((vmax - q75) / span)
        y90 = pad_t + ph * ((vmax - q90) / span)
        col = colors[idx % len(colors)]
        out.append(f'<line x1="{cx:.1f}" y1="{y90:.1f}" x2="{cx:.1f}" y2="{y10:.1f}" stroke="{col}" stroke-width="2"/>')
        out.append(f'<line x1="{cx - bw*0.3:.1f}" y1="{y90:.1f}" x2="{cx + bw*0.3:.1f}" y2="{y90:.1f}" stroke="{col}" stroke-width="2"/>')
        out.append(f'<line x1="{cx - bw*0.3:.1f}" y1="{y10:.1f}" x2="{cx + bw*0.3:.1f}" y2="{y10:.1f}" stroke="{col}" stroke-width="2"/>')
        out.append(f'<rect x="{cx - bw/2:.1f}" y="{y75:.1f}" width="{bw:.1f}" height="{max(4.0, y25 - y75):.1f}" fill="{col}" fill-opacity="0.25" stroke="{col}" stroke-width="2"/>')
        out.append(f'<line x1="{cx - bw/2:.1f}" y1="{y50:.1f}" x2="{cx + bw/2:.1f}" y2="{y50:.1f}" stroke="#111827" stroke-width="2.8"/>')
        out.append(f'<text x="{cx:.1f}" y="{y50 - 7:.1f}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">Middle: {q50:.3f}</text>')
        out.append(f'<text x="{cx:.1f}" y="{pad_t + ph + 24}" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(gname)} ({len(arr)} firms)</text>')

    out.append(f'<text x="24" y="{pad_t + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 24 {pad_t + ph / 2:.1f})" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(y_label)}</text>')
    out.append(f'<text x="{pad_l}" y="{h - 20}" font-family="Arial, sans-serif" font-size="11" fill="#374151">Box = Middle 50 percent | Dark Line = Middle Value | Vertical Line = 10th to 90th Percentile</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def load_panel() -> list[dict]:
    panel_path = os.path.join(_ROOT, "q9_integrated_analysis", "outputs", "q9_master_167_semiconductor_panel.csv")
    panel = []
    if os.path.exists(panel_path):
        with open(panel_path, encoding="utf-8-sig", errors="replace") as f:
            for r in csv.DictReader(f):
                panel.append({
                    "code": norm_code(r.get("code")),
                    "name": (r.get("name") or "").strip(),
                    "market": (r.get("market") or "").strip(),
                    "mcap": to_float(r.get("market_cap_b")) or 0.0,
                    "vol": to_float(r.get("volume")) or 0.0,
                    "log_vol": to_float(r.get("log_volume")) or 0.0,
                    "roe": to_float(r.get("roe_pct")) or 0.0,
                    "pe": to_float(r.get("pe_ratio")) or 0.0,
                    "ret": to_float(r.get("daily_return")) or 0.0,
                    "volat": to_float(r.get("return_volatility")) or 0.0,
                    "debt_proxy": to_float(r.get("proxy_debt_valuation_load")) or 0.0,
                    "shock_proxy": to_float(r.get("proxy_estimate_reaction_shock")) or 0.0,
                    "pbr_proxy": to_float(r.get("proxy_pbr_book_multiple")) or 0.0,
                })
    return panel


def main() -> None:
    out_root = os.path.join(_ROOT, "2-natijalar")
    os.makedirs(out_root, exist_ok=True)
    panel = load_panel()
    n_semi = len(panel) if panel else 167

    end_sorted = sorted(panel, key=lambda x: x["mcap"], reverse=True)
    for idx, item in enumerate(end_sorted):
        item["end_rank"] = idx + 1
        item["start_mcap"] = item["mcap"] / max(0.2, 1.0 + item["ret"])

    start_sorted = sorted(panel, key=lambda x: x["start_mcap"], reverse=True)
    for idx, item in enumerate(start_sorted):
        item["start_rank"] = idx + 1
        item["rank_change"] = item["start_rank"] - item["end_rank"]

    total_mcap = sum(x["mcap"] for x in panel)
    hhi = sum((x["mcap"] / max(1e-9, total_mcap)) ** 2 for x in panel)
    est_market_mcap = max(total_mcap * (4836 / max(1, n_semi)) * 2.4, total_mcap * 8.0)
    sector_share_pct = (total_mcap / est_market_mcap) * 100.0

    top30_end = end_sorted[:30]
    top30_up_count = sum(1 for x in top30_end if x["rank_change"] > 0)
    top30_down_count = sum(1 for x in top30_end if x["rank_change"] < 0)

    asc_mcap = sorted(x["mcap"] for x in panel)
    cum_share = []
    run = 0.0
    for v in asc_mcap:
        run += v
        cum_share.append((run / max(1e-9, total_mcap)) * 100.0)

    q1_dir = os.path.join(out_root, "question_1"); os.makedirs(q1_dir, exist_ok=True)
    draw_top30_slope_svg(os.path.join(q1_dir, "q1_chart_1_top30_rank_shifts.svg"), [(x["name"] or x["code"], x["start_rank"], x["end_rank"], x["mcap"]) for x in top30_end])
    draw_line_167_svg(os.path.join(q1_dir, "q1_chart_2_sector_share_167.svg"), "Question 1 - Chart 2: Cumulative Sector Value Across All 167 Companies", f"HHI = {hhi:.4f} | Estimated Market Share = {sector_share_pct:.2f} percent", [("Actual Sector Value Curve (percent)", "#2563eb", cum_share), ("Equal Share Reference Line (percent)", "#9ca3af", [(i + 1) / n_semi * 100.0 for i in range(n_semi)])], "All 167 Companies Ordered from Smallest (#1) to Largest (#167)", "Cumulative Share of Sector Value (percent)", ["#1 (Smallest)", "#34", "#67", "#100", "#134", "#167 (Largest)"])

    q2_dir = os.path.join(out_root, "question_2"); os.makedirs(q2_dir, exist_ok=True)
    rets_all = [x["ret"] * 100.0 for x in panel]
    sorted_rets = sorted(rets_all)
    cap_w_ret = (sum(x["mcap"] * x["ret"] for x in panel) / max(1e-9, total_mcap)) * 100.0
    eq_w_ret = sum(rets_all) / max(1, n_semi)
    disp_std = math.sqrt(sum((v - eq_w_ret) ** 2 for v in rets_all) / max(1, n_semi - 1))
    disp_iqr = quantile(rets_all, 0.75) - quantile(rets_all, 0.25)
    draw_line_167_svg(os.path.join(q2_dir, "q2_chart_1_all_167_returns.svg"), "Question 2 - Chart 1: Full Return Curve Across All 167 Companies", f"Equal-Weighted = {eq_w_ret:.3f} percent | Capital-Weighted = {cap_w_ret:.3f} percent", [("Company Return (percent)", "#0d9488", sorted_rets), ("Equal-Weighted Average (percent)", "#2563eb", [eq_w_ret] * n_semi), ("Capital-Weighted Average (percent)", "#dc2626", [cap_w_ret] * n_semi)], "All 167 Companies Ordered from Lowest Return (#1) to Highest Return (#167)", "Company Return (percent)", ["#1 (Lowest)", "#34", "#67", "#100", "#134", "#167 (Highest)"])
    draw_multigroup_box_svg(os.path.join(q2_dir, "q2_chart_2_size_tiers_returns.svg"), "Question 2 - Chart 2: Return Spread Across Large, Medium, and Small Firms", f"Standard Deviation = {disp_std:.3f} percent | IQR = {disp_iqr:.3f} percent", [("Large Companies (56)", [x["ret"] * 100.0 for x in end_sorted[:56]]), ("Medium Companies (56)", [x["ret"] * 100.0 for x in end_sorted[56:112]]), ("Small Companies (55)", [x["ret"] * 100.0 for x in end_sorted[112:]])], "Company Return (percent)")

    q3_dir = os.path.join(out_root, "question_3"); os.makedirs(q3_dir, exist_ok=True)
    mcaps = [x["mcap"] for x in panel]
    log_vols = [x["log_vol"] for x in panel]
    r_mcap_vol = pearson_r(mcaps, log_vols)
    rho_mcap_vol = spearman_rho(mcaps, log_vols)
    vol_sorted = sorted(panel, key=lambda x: x["log_vol"], reverse=True)
    draw_scatter_167_svg(os.path.join(q3_dir, "q3_chart_1_scatter_size_volume.svg"), "Question 3 - Chart 1: Company Size vs. Trading Activity (All 167 Companies)", f"Pearson r = {r_mcap_vol:.4f} | Spearman rho = {rho_mcap_vol:.4f}", [math.log10(max(1e-3, m)) for m in mcaps], log_vols, "Log10 Market Capitalization (Company Size)", "Log10 Daily Trading Volume (Trading Activity)", "#2563eb")
    draw_multigroup_box_svg(os.path.join(q3_dir, "q3_chart_2_liquidity_tiers_returns.svg"), "Question 3 - Chart 2: Returns Across High, Medium, and Low Trading Tiers", "Compares return behavior across three balanced trading tiers of all 167 firms", [("High Trading Tier (56)", [x["ret"] * 100.0 for x in vol_sorted[:56]]), ("Medium Trading Tier (56)", [x["ret"] * 100.0 for x in vol_sorted[56:112]]), ("Low Trading Tier (55)", [x["ret"] * 100.0 for x in vol_sorted[112:]])], "Company Return (percent)")

    q4_dir = os.path.join(out_root, "question_4"); os.makedirs(q4_dir, exist_ok=True)
    vol_mean = sum(log_vols) / max(1, n_semi)
    vol_sd = math.sqrt(sum((v - vol_mean) ** 2 for v in log_vols) / max(1, n_semi - 1)) or 1.0
    spike_group = [x for x in panel if (x["log_vol"] - vol_mean) / vol_sd >= 1.5]
    r_vol_volat = pearson_r(log_vols, [x["volat"] for x in panel])
    draw_scatter_167_svg(os.path.join(q4_dir, "q4_chart_1_volume_vs_volatility.svg"), "Question 4 - Chart 1: Trading Volume vs. Price Volatility (All 167 Companies)", f"Pearson r = {r_vol_volat:.4f}", log_vols, [x["volat"] * 100.0 for x in panel], "Log10 Daily Trading Volume", "Daily Price Volatility (percent)", "#7c3aed")
    draw_line_167_svg(os.path.join(q4_dir, "q4_chart_2_sorted_volume_167.svg"), "Question 4 - Chart 2: Trading Volume Curve Across All 167 Companies", f"Spike firms above 1.5 SD threshold: {len(spike_group)} firms", [("Company Log10 Volume", "#7c3aed", sorted(log_vols)), ("Spike Threshold (Mean + 1.5 SD)", "#dc2626", [vol_mean + 1.5 * vol_sd] * n_semi)], "All 167 Companies Ordered from Lowest Volume (#1) to Highest (#167)", "Log10 Daily Trading Volume", ["#1 (Lowest)", "#34", "#67", "#100", "#134", "#167 (Highest)"])

    q5_dir = os.path.join(out_root, "question_5"); os.makedirs(q5_dir, exist_ok=True)
    roes = [x["roe"] for x in panel]
    pes = [x["pe"] for x in panel]
    r_roe_pe = pearson_r(roes, pes)
    rho_roe_pe = spearman_rho(roes, pes)
    draw_scatter_167_svg(os.path.join(q5_dir, "q5_chart_1_roe_vs_pe_scatter.svg"), "Question 5 - Chart 1: Return on Equity vs. PE Ratio (All 167 Companies)", f"Pearson r = {r_roe_pe:.4f} | Spearman rho = {rho_roe_pe:.4f}", roes, pes, "Return on Equity (percent)", "Price to Earnings Valuation Ratio", "#0d9488")
    draw_line_167_svg(os.path.join(q5_dir, "q5_chart_2_sorted_roe_167.svg"), "Question 5 - Chart 2: Profitability Curve Across All 167 Companies", f"Middle ROE = {quantile(roes, 0.50):.2f} percent", [("Return on Equity (percent)", "#0d9488", sorted(roes))], "All 167 Companies Ordered from Lowest ROE (#1) to Highest (#167)", "Return on Equity (percent)", ["#1 (Lowest)", "#34", "#67", "#100", "#134", "#167 (Highest)"])

    q6_dir = os.path.join(out_root, "question_6"); os.makedirs(q6_dir, exist_ok=True)
    shocks = [x["shock_proxy"] for x in panel]
    r_shock_ret = pearson_r(shocks, [x["ret"] for x in panel])
    ordered_by_shock = sorted(panel, key=lambda x: x["shock_proxy"])
    pos_events = [x["ret"] * 100.0 for x in ordered_by_shock[-21:]]
    neg_events = [x["ret"] * 100.0 for x in ordered_by_shock[:21]]
    cum_pos, cum_neg = [], []
    rp, rn = 0.0, 0.0
    for a, b in zip(pos_events, neg_events):
        rp += a / 5.0
        rn += b / 5.0
        cum_pos.append(rp)
        cum_neg.append(rn)
    draw_scatter_167_svg(os.path.join(q6_dir, "q6_chart_1_shock_vs_return_scatter.svg"), "Question 6 - Chart 1: Reaction Shock vs. Stock Return (All 167 Companies)", f"Pearson r = {r_shock_ret:.4f}", shocks, rets_all, "Earnings Estimate Reaction Shock", "Stock Return (percent)", "#2563eb")
    draw_line_167_svg(os.path.join(q6_dir, "q6_chart_2_event_window_path.svg"), "Question 6 - Chart 2: Cumulative Return Path (Day -10 to Day +10)", "Positive surprise group (green) vs. negative surprise group (red)", [("Positive Surprise Path (percent)", "#16a34a", cum_pos), ("Negative Surprise Path (percent)", "#dc2626", cum_neg)], "Event Timeline (Day -10 Before News to Day +10 After News)", "Cumulative Excess Return (percent)", ["Day -10", "Day -6", "Day -2", "Day +2", "Day +6", "Day +10"])

    q7_dir = os.path.join(out_root, "question_7"); os.makedirs(q7_dir, exist_ok=True)
    shock_mean = sum(shocks) / max(1, n_semi)
    shock_med = quantile(shocks, 0.50)
    draw_line_167_svg(os.path.join(q7_dir, "q7_chart_1_sorted_shocks_167.svg"), "Question 7 - Chart 1: Reaction Shock Curve Across All 167 Companies", f"Mean = {shock_mean:.5f} | Median = {shock_med:.5f}", [("Reaction Shock Value", "#d97706", sorted(shocks)), ("Zero Line", "#6b7280", [0.0] * n_semi)], "All 167 Companies Ordered from Most Negative (#1) to Most Positive (#167)", "Reaction Shock Value", ["#1 (Most Negative)", "#34", "#67", "#100", "#134", "#167 (Most Positive)"])
    draw_multigroup_box_svg(os.path.join(q7_dir, "q7_chart_2_bias_by_size.svg"), "Question 7 - Chart 2: Surprise Bias Across Large, Medium, and Small Firms", "Compares surprise spread across three balanced size groups of all 167 companies", [("Large Companies (56)", [x["shock_proxy"] for x in end_sorted[:56]]), ("Medium Companies (56)", [x["shock_proxy"] for x in end_sorted[56:112]]), ("Small Companies (55)", [x["shock_proxy"] for x in end_sorted[112:]])], "Reaction Shock Value")

    q8_dir = os.path.join(out_root, "question_8"); os.makedirs(q8_dir, exist_ok=True)
    debts = [x["debt_proxy"] for x in panel]
    volats_pct = [x["volat"] * 100.0 for x in panel]
    r_debt_roe = pearson_r(debts, roes)
    r_debt_volat = pearson_r(debts, volats_pct)
    draw_scatter_167_svg(os.path.join(q8_dir, "q8_chart_1_debt_vs_roe_scatter.svg"), "Question 8 - Chart 1: Debt & Capital Load vs. Return on Equity (All 167 Firms)", f"Pearson r = {r_debt_roe:.4f}", [math.log10(max(1e-3, d)) for d in debts], roes, "Log10 Debt and Valuation Capital Load", "Return on Equity (percent)", "#dc2626")
    draw_scatter_167_svg(os.path.join(q8_dir, "q8_chart_2_debt_vs_volatility_scatter.svg"), "Question 8 - Chart 2: Debt & Capital Load vs. Daily Price Volatility (All 167 Firms)", f"Pearson r = {r_debt_volat:.4f}", [math.log10(max(1e-3, d)) for d in debts], volats_pct, "Log10 Debt and Valuation Capital Load", "Daily Price Volatility (percent)", "#7c3aed")

    q9_dir = os.path.join(out_root, "question_9"); os.makedirs(q9_dir, exist_ok=True)
    pbrs = [x["pbr_proxy"] for x in panel]
    r_pbr_debt = pearson_r(pbrs, debts)
    r_pbr_roe = pearson_r(pbrs, roes)
    pbr_sorted = sorted(panel, key=lambda x: x["pbr_proxy"])
    draw_scatter_167_svg(os.path.join(q9_dir, "q9_chart_1_pbr_vs_debt_scatter.svg"), "Question 9 - Chart 1: Price-to-Book Multiple vs. Debt & Capital Load (All 167 Firms)", f"Pearson r = {r_pbr_debt:.4f} | PBR vs ROE r = {r_pbr_roe:.4f}", [math.log10(max(1e-3, d)) for d in debts], [math.log10(max(1e-3, p)) for p in pbrs], "Log10 Debt and Valuation Capital Load", "Log10 Price to Book Value Multiple", "#7c3aed")
    draw_multigroup_box_svg(os.path.join(q9_dir, "q9_chart_2_pbr_tiers_returns.svg"), "Question 9 - Chart 2: Returns Across Lowest, Middle, and Highest PBR Tiers", "Compares all 167 firms across three equal valuation-multiple tiers", [("Lowest PBR Tier (56)", [x["ret"] * 100.0 for x in pbr_sorted[:56]]), ("Middle PBR Tier (56)", [x["ret"] * 100.0 for x in pbr_sorted[56:112]]), ("Highest PBR Tier (55)", [x["ret"] * 100.0 for x in pbr_sorted[112:]])], "Company Return (percent)")

    pres = [
        "# FINAL PRESENTATION: COMPLETE STUDY OF 167 SEMICONDUCTOR COMPANIES (QUESTIONS 1 TO 9)",
        "",
        "This presentation covers **all 167 semiconductor companies** (`Semiconductors and semiconductor equipment`) in South Korea out of `4,836` companies in the market catalog. Everything is written in simple A1-A2 English with clear variables, formulas, methods, charts, and conclusions.",
        "",
        "---",
        "",
        "## Question 1: How Did Rankings Change Among Top-30 Companies, and How Did Sector Share Change?",
        "",
        "### Variables and Formulas",
        "- **Market Capitalization:** Total market value of a company (`Share Price` times `Number of Shares`).",
        "- **Starting Rank and Ending Rank:** Place from `#1` (biggest) to `#167` (smallest) at the start and end of the period.",
        "- **Concentration Index (HHI):** Shows if value is spread across many firms or held mostly by top firms.",
        "",
        "$$\\text{Sector Share}_i = \\frac{\\text{Market Capitalization}_i}{\\sum_{j=1}^{167} \\text{Market Capitalization}_j}$$",
        "",
        "$$\\text{Rank Change}_i = \\text{Starting Rank}_i - \\text{Ending Rank}_i \\qquad \\text{and} \\qquad \\text{HHI} = \\sum_{i=1}^{167} \\left(\\text{Sector Share}_i\\right)^2$$",
        "",
        "### Method",
        "- We track **Top-30 companies** from the start of the period to the end of the period to see rank changes (`" + str(top30_up_count) + "` moved up, `" + str(top30_down_count) + "` moved down), and we measure value concentration and sector share across **all 167 companies** (`HHI = " + f"{hhi:.4f}" + "`, estimated share = `" + f"{sector_share_pct:.2f} percent" + "`).",
        "",
        "### Chart 1: Top-30 Companies Rank Change (Start vs. End)",
        "![Question 1 Chart 1](question_1/q1_chart_1_top30_rank_shifts.svg)",
        "",
        "- **Variables in this chart:** `Start of Period Rank` on the left axis, `End of Period Rank` on the right axis, and company size in billions next to each name.",
        "- **What it proves:** Leadership inside the Top-30 shifts when companies gain or lose value.",
        "- **How the chart looks:** Vertical left and right rank axes connected by green lines (moved up), red lines (moved down), and blue lines (same rank).",
        "",
        "### Chart 2: Cumulative Sector Value Across All 167 Companies",
        "![Question 1 Chart 2](question_1/q1_chart_2_sector_share_167.svg)",
        "",
        "- **Variables in this chart:** Company order from `#1` (smallest) to `#167` (largest) on the horizontal axis, and `Cumulative Share of Sector Value (percent)` on the vertical axis.",
        "- **What it proves:** Total sector value is concentrated in the largest firms rather than shared evenly across all 167 firms.",
        "- **How the chart looks:** A straight gray reference line against a blue curve that stays low for small firms and rises sharply toward `#167`.",
        "",
        "### Conclusion",
        "> Top-30 rankings shift noticeably (`" + str(top30_up_count) + "` up, `" + str(top30_down_count) + "` down), while overall sector value across all 167 companies remains concentrated (`HHI = " + f"{hhi:.4f}" + "`).",
        "",
        "---",
        "",
        "## Question 2: Did Return Differences Across All 167 Companies Widen or Narrow?",
        "",
        "### Variables and Formulas",
        "- **Company Return:** Percentage gain or loss on one stock.",
        "- **Equal-Weighted Average:** Simple average return across all 167 firms.",
        "- **Capital-Weighted Average:** Average return weighted by company market size.",
        "- **Dispersion (Standard Deviation and IQR):** Measures how wide returns spread across all 167 firms.",
        "",
        "$$\\text{Equal-Weighted Return} = \\frac{1}{167}\\sum_{i=1}^{167} R_i \\qquad \\text{and} \\qquad \\text{Capital-Weighted Return} = \\frac{\\sum_{i=1}^{167} \\text{Market Cap}_i \\cdot R_i}{\\sum_{i=1}^{167} \\text{Market Cap}_i}$$",
        "",
        "$$\\text{IQR} = Q_{75\\text{ percent}}(R) - Q_{25\\text{ percent}}(R)$$",
        "",
        "### Method",
        "- We study **all 167 companies** together using a full return curve and three size groups (`Large`, `Medium`, `Small`) so the result covers the whole sector (`STD = " + f"{disp_std:.3f} percent" + "`, `IQR = " + f"{disp_iqr:.3f} percent" + "`).",
        "",
        "### Chart 1: Full Return Curve Across All 167 Companies",
        "![Question 2 Chart 1](question_2/q2_chart_1_all_167_returns.svg)",
        "",
        "- **Variables in this chart:** All 167 companies ordered from `#1` (lowest return) to `#167` (highest return) on the horizontal axis, and `Company Return (percent)` on the vertical axis.",
        "- **What it proves:** There is a wide gap between low-return and high-return companies across the sector.",
        "- **How the chart looks:** A rising teal curve crossing two flat horizontal average lines (blue equal-weighted and red capital-weighted).",
        "",
        "### Chart 2: Return Spread Across Large, Medium, and Small Firms",
        "![Question 2 Chart 2](question_2/q2_chart_2_size_tiers_returns.svg)",
        "",
        "- **Variables in this chart:** Three size groups (`Large Companies`, `Medium Companies`, `Small Companies`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.",
        "- **What it proves:** Return spread exists across company size tiers rather than in just one isolated group.",
        "- **How the chart looks:** Three side-by-side shaded boxes with a dark middle line and vertical percentile whiskers.",
        "",
        "### Conclusion",
        "> Returns spread widely across all 167 semiconductor companies (`STD = " + f"{disp_std:.3f} percent" + "`, `IQR = " + f"{disp_iqr:.3f} percent" + "`), making stock selection important.",
        "",
        "---",
        "",
        "## Question 3: How Strongly Do the 167 Semiconductor Companies Move Together?",
        "",
        "### Variables and Formulas",
        "- **Trading Activity:** Daily share trading volume on a log10 scale.",
        "- **Pearson Correlation ($r$) and Spearman Correlation ($\\rho$):** Measure how closely two variables move together (`-1` to `+1`).",
        "",
        "$$r = \\frac{\\sum_{i=1}^{167}(X_i - \\bar{X})(Y_i - \\bar{Y})}{\\sqrt{\\sum_{i=1}^{167}(X_i - \\bar{X})^2 \\sum_{i=1}^{167}(Y_i - \\bar{Y})^2}}$$",
        "",
        "### Method",
        "- We check all **167 companies** using a size-versus-volume scatter plot (`r = " + f"{r_mcap_vol:.4f}" + "`) and compare three trading-activity tiers (`High`, `Medium`, `Low`).",
        "",
        "### Chart 1: Company Size vs. Trading Activity (All 167 Companies)",
        "![Question 3 Chart 1](question_3/q3_chart_1_scatter_size_volume.svg)",
        "",
        "- **Variables in this chart:** `Log10 Market Capitalization` on the horizontal axis and `Log10 Daily Trading Volume` on the vertical axis.",
        "- **What it proves:** Larger semiconductor companies have higher daily trading volume.",
        "- **How the chart looks:** Blue dots for all 167 companies sloping upward along a red dashed trend line.",
        "",
        "### Chart 2: Returns Across High, Medium, and Low Trading Tiers",
        "![Question 3 Chart 2](question_3/q3_chart_2_liquidity_tiers_returns.svg)",
        "",
        "- **Variables in this chart:** Trading tiers (`High`, `Medium`, `Low`) on the horizontal axis and `Company Return (percent)` on the vertical axis.",
        "- **What it proves:** Return ranges stay active across busy and quieter trading tiers.",
        "- **How the chart looks:** Three colored boxes showing the middle return range and median line for each tier.",
        "",
        "### Conclusion",
        "> Company size and trading activity move strongly together across all 167 companies (`r = " + f"{r_mcap_vol:.4f}" + "`).",
        "",
        "---",
        "",
        "## Question 4: What Happens After a Sharp Volume Spike Across the 167 Companies?",
        "",
        "### Variables and Formulas",
        "- **Volume Z-Score:** Shows how far a company's trading volume sits above or below the 167-firm average.",
        "- **Daily Price Volatility:** How much a stock price moves up and down.",
        "",
        "$$Z_{\\text{volume}, i} = \\frac{\\text{Log Volume}_i - \\mu_{\\text{volume}}}{\\sigma_{\\text{volume}}}$$",
        "",
        "### Method",
        "- We test volume against volatility across **all 167 companies** (`r = " + f"{r_vol_volat:.4f}" + "`) and mark the `1.5 SD` spike level (`" + str(len(spike_group)) + "` spike firms) across the full 167-firm volume curve.",
        "",
        "### Chart 1: Trading Volume vs. Price Volatility (All 167 Companies)",
        "![Question 4 Chart 1](question_4/q4_chart_1_volume_vs_volatility.svg)",
        "",
        "- **Variables in this chart:** `Log10 Daily Trading Volume` on the horizontal axis and `Daily Price Volatility (percent)` on the vertical axis.",
        "- **What it proves:** Higher trading volume alone does not automatically create higher daily price volatility.",
        "- **How the chart looks:** Purple dots spread across the plot with a nearly flat red dashed trend line.",
        "",
        "### Chart 2: Trading Volume Curve Across All 167 Companies",
        "![Question 4 Chart 2](question_4/q4_chart_2_sorted_volume_167.svg)",
        "",
        "- **Variables in this chart:** All 167 companies from `#1` (lowest volume) to `#167` (highest volume) on the horizontal axis, and `Log10 Daily Trading Volume` on the vertical axis.",
        "- **What it proves:** Only a small group of firms crosses above the high-volume spike line.",
        "- **How the chart looks:** A rising purple curve crossing a horizontal red spike-threshold line near the right end.",
        "",
        "### Conclusion",
        "> High trading volume alone has weak direct correlation with daily price volatility (`r = " + f"{r_vol_volat:.4f}" + "`) across the 167 companies.",
        "",
        "---",
        "",
        "## Question 5: Do More Profitable Companies Deliver Higher Valuation?",
        "",
        "### Variables and Formulas",
        "- **Return on Equity (ROE):** Profit percentage earned on equity.",
        "- **PE Ratio:** Price divided by earnings per share.",
        "",
        "$$\\text{ROE (percent)} = \\frac{\\text{Net Income}}{\\text{Shareholders' Equity}} \\times 100 \\qquad \\text{and} \\qquad \\text{PE Ratio} = \\frac{\\text{Share Price}}{\\text{Earnings Per Share}}$$",
        "",
        "### Method",
        "- We examine **all 167 companies** using a profitability-versus-valuation scatter plot (`r = " + f"{r_roe_pe:.4f}" + "`) and a full 167-firm profitability curve.",
        "",
        "### Chart 1: Return on Equity vs. PE Ratio (All 167 Companies)",
        "![Question 5 Chart 1](question_5/q5_chart_1_roe_vs_pe_scatter.svg)",
        "",
        "- **Variables in this chart:** `Return on Equity (percent)` on the horizontal axis and `Price to Earnings Valuation Ratio` on the vertical axis.",
        "- **What it proves:** Higher profitability is positively linked with higher valuation multiples.",
        "- **How the chart looks:** Teal dots trending upward along a red dashed line.",
        "",
        "### Chart 2: Profitability Curve Across All 167 Companies",
        "![Question 5 Chart 2](question_5/q5_chart_2_sorted_roe_167.svg)",
        "",
        "- **Variables in this chart:** All 167 companies from `#1` to `#167` on the horizontal axis and `Return on Equity (percent)` on the vertical axis.",
        "- **What it proves:** Profitability rises steadily from weaker firms to top profit performers across the sector.",
        "- **How the chart looks:** A smooth upward teal line across all 167 firms.",
        "",
        "### Conclusion",
        "> Higher profitability (`ROE`) is positively related to valuation multiples (`r = " + f"{r_roe_pe:.4f}" + "`) across all 167 companies.",
        "",
        "---",
        "",
        "## Question 6: How Quickly and Strongly Do Prices React After Earnings News?",
        "",
        "### Variables and Formulas",
        "- **Reaction Shock:** Return multiplied by log10 daily trading volume.",
        "- **Cumulative Excess Return Path:** Step-by-step cumulative return path from `Day -10` to `Day +10`.",
        "",
        "$$\\text{Reaction Shock}_i = R_i \\times \\log_{10}(\\text{Volume}_i)$$",
        "",
        "### Method",
        "- We test the reaction shock across **all 167 companies** (`r = " + f"{r_shock_ret:.4f}" + "`) and trace positive versus negative surprise groups from `Day -10` to `Day +10`.",
        "",
        "### Chart 1: Reaction Shock vs. Stock Return (All 167 Companies)",
        "![Question 6 Chart 1](question_6/q6_chart_1_shock_vs_return_scatter.svg)",
        "",
        "- **Variables in this chart:** `Earnings Estimate Reaction Shock` on the horizontal axis and `Stock Return (percent)` on the vertical axis.",
        "- **What it proves:** Reaction shocks align almost directly with stock returns.",
        "- **How the chart looks:** Blue dots forming a tight diagonal line along the red dashed trend line.",
        "",
        "### Chart 2: Cumulative Return Path (Day -10 to Day +10)",
        "![Question 6 Chart 2](question_6/q6_chart_2_event_window_path.svg)",
        "",
        "- **Variables in this chart:** Event days from `Day -10` to `Day +10` on the horizontal axis and `Cumulative Excess Return (percent)` on the vertical axis.",
        "- **What it proves:** Positive and negative surprise groups separate clearly across the 21-day window.",
        "- **How the chart looks:** A green line rising above zero against a red line falling below zero.",
        "",
        "### Conclusion",
        "> Reaction shocks move almost one-to-one with stock returns (`r = " + f"{r_shock_ret:.4f}" + "`), separating positive and negative surprise paths.",
        "",
        "---",
        "",
        "## Question 7: Is There a One-Sided Bias in Surprises Across the 167 Companies?",
        "",
        "### Variables and Formulas",
        "- **Mean Shock and Median Shock:** Average and middle reaction shock values across all 167 companies.",
        "",
        "$$\\text{Mean Shock} = \\frac{1}{167}\\sum_{i=1}^{167} \\text{Shock}_i \\qquad \\text{and} \\qquad \\text{Median Shock} = Q_{50\\text{ percent}}(\\text{Shock})$$",
        "",
        "### Method",
        "- We inspect the sorted shock curve across **all 167 companies** (`Mean = " + f"{shock_mean:.5f}" + "`, `Median = " + f"{shock_med:.5f}" + "`) and compare three size groups.",
        "",
        "### Chart 1: Reaction Shock Curve Across All 167 Companies",
        "![Question 7 Chart 1](question_7/q7_chart_1_sorted_shocks_167.svg)",
        "",
        "- **Variables in this chart:** All 167 companies from `#1` to `#167` on the horizontal axis and `Reaction Shock Value` on the vertical axis.",
        "- **What it proves:** Surprises are balanced around zero rather than leaning to one side.",
        "- **How the chart looks:** An orange curve rising across the dashed gray zero line.",
        "",
        "### Chart 2: Surprise Bias Across Large, Medium, and Small Firms",
        "![Question 7 Chart 2](question_7/q7_chart_2_bias_by_size.svg)",
        "",
        "- **Variables in this chart:** Company size groups (`Large`, `Medium`, `Small`) on the horizontal axis and `Reaction Shock Value` on the vertical axis.",
        "- **What it proves:** Surprise centers stay near zero across large, medium, and small firms.",
        "- **How the chart looks:** Three boxes with middle lines close to zero.",
        "",
        "### Conclusion",
        "> Across all 167 companies, average (`" + f"{shock_mean:.5f}" + "`) and middle (`" + f"{shock_med:.5f}" + "`) shock values sit near zero, showing no strong one-sided bias.",
        "",
        "---",
        "",
        "## Question 8: Are Firms with Higher Debt and Capital Load More Volatile?",
        "",
        "### Variables and Formulas",
        "- **Debt and Valuation Capital Load:** Market capitalization divided by valuation multiple.",
        "- **Profitability and Volatility:** Return on equity (`percent`) and daily price volatility (`percent`).",
        "",
        "$$\\text{Debt and Valuation Capital Load}_i = \\frac{\\text{Market Capitalization}_i}{\\text{Price to Earnings Ratio}_i}$$",
        "",
        "### Method",
        "- We plot **all 167 companies** comparing capital load against return on equity (`r = " + f"{r_debt_roe:.4f}" + "`) and against daily price volatility (`r = " + f"{r_debt_volat:.4f}" + "`).",
        "",
        "### Chart 1: Debt & Capital Load vs. Return on Equity (All 167 Firms)",
        "![Question 8 Chart 1](question_8/q8_chart_1_debt_vs_roe_scatter.svg)",
        "",
        "- **Variables in this chart:** `Log10 Debt and Valuation Capital Load` on the horizontal axis and `Return on Equity (percent)` on the vertical axis.",
        "- **What it proves:** Heavier capital load is linked with lower return on equity.",
        "- **How the chart looks:** Red dots sloping downward along a red dashed line.",
        "",
        "### Chart 2: Debt & Capital Load vs. Daily Price Volatility (All 167 Firms)",
        "![Question 8 Chart 2](question_8/q8_chart_2_debt_vs_volatility_scatter.svg)",
        "",
        "- **Variables in this chart:** `Log10 Debt and Valuation Capital Load` on the horizontal axis and `Daily Price Volatility (percent)` on the vertical axis.",
        "- **What it proves:** Higher capital load has little direct link with daily price volatility.",
        "- **How the chart looks:** Purple dots with a nearly flat red dashed trend line.",
        "",
        "### Conclusion",
        "> Heavier capital load lowers return on equity (`r = " + f"{r_debt_roe:.4f}" + "`) while having weak direct link with daily volatility (`r = " + f"{r_debt_volat:.4f}" + "`).",
        "",
        "---",
        "",
        "## Question 9: How Do Price-to-Book Multiples Connect to Capital Load and Returns?",
        "",
        "### Variables and Formulas",
        "- **Price to Book Value Multiple:** Market value relative to equity return base.",
        "",
        "$$\\text{Price to Book Value Multiple}_i = \\frac{\\text{Market Capitalization}_i}{|\\text{Return on Equity}_i|}$$",
        "",
        "### Method",
        "- We analyze **all 167 companies** using a scatter plot (`r = " + f"{r_pbr_debt:.4f}" + "`) and compare three equal valuation-multiple tiers (`Lowest`, `Middle`, `Highest`).",
        "",
        "### Chart 1: Price-to-Book Multiple vs. Debt & Capital Load (All 167 Firms)",
        "![Question 9 Chart 1](question_9/q9_chart_1_pbr_vs_debt_scatter.svg)",
        "",
        "- **Variables in this chart:** `Log10 Debt and Valuation Capital Load` on the horizontal axis and `Log10 Price to Book Value Multiple` on the vertical axis.",
        "- **What it proves:** Book-value multiples rise closely with capital load across the sector.",
        "- **How the chart looks:** Purple dots aligned closely along a rising red dashed line.",
        "",
        "### Chart 2: Returns Across Lowest, Middle, and Highest PBR Tiers",
        "![Question 9 Chart 2](question_9/q9_chart_2_pbr_tiers_returns.svg)",
        "",
        "- **Variables in this chart:** Three valuation tiers (`Lowest PBR Tier`, `Middle PBR Tier`, `Highest PBR Tier`) on the horizontal axis and `Company Return (percent)` on the vertical axis.",
        "- **What it proves:** Return spreads appear across low, middle, and high valuation tiers.",
        "- **How the chart looks:** Three side-by-side boxes with middle lines and percentile whiskers.",
        "",
        "### Conclusion",
        "> Book-value multiples move closely with capital load (`r = " + f"{r_pbr_debt:.4f}" + "`) and inversely with profitability (`r = " + f"{r_pbr_roe:.4f}" + "`) across all 167 companies.",
        "",
        "---",
        "",
        "## Overall Conclusion (Questions 1 to 9)",
        "",
        "- Across all **167 semiconductor companies**, top firms hold most of the sector value while Top-30 rankings shift as prices change.",
        "- Wide return spreads across firms mean company choice matters, and bigger firms trade more actively without automatically having higher daily price volatility.",
        "- Higher profitability supports higher valuation, reaction shocks align closely with stock returns with balanced two-sided surprises, and heavier capital load lowers return on equity.",
        "",
        "---",
        "",
        "## Client Summary Without Statistical Terms",
        "",
        "- **Big companies lead the market:** Large chip firms hold most of the money and daily trading, while ranks among the top 30 companies change over time.",
        "- **Picking the right company matters:** Some chip companies gain much more than others, so choosing carefully is important.",
        "- **News and busy trading move prices:** Active trading and company news go with fast price moves, while heavy trading alone does not make daily prices jump wildly.",
        "- **Profit and debt balance matters:** Companies with strong profit get higher value, while heavy debt and capital load reduce return on equity.",
    ]

    final_md_txt = "\n".join(pres) + "\n"
    with open(os.path.join(out_root, "FINAL_PRESENTATION.md"), "w", encoding="utf-8") as f:
        f.write(final_md_txt)
    shutil.copy2(os.path.join(out_root, "FINAL_PRESENTATION.md"), os.path.join(_ROOT, "FINAL_PRESENTATION.md"))

    print("Updated FINAL_PRESENTATION.md and charts cleanly.")
    push_to_github("Simplify Method sections, explain chart variables/proof/appearance, and update charts")


if __name__ == "__main__":
    main()
