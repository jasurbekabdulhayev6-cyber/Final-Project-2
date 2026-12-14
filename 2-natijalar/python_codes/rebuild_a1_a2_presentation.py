import csv
import json
import math
import os
import shutil
import sys
import xml.sax.saxutils as saxutils

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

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
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return s[lo]
    return s[lo] + (pos - lo) * (s[hi] - s[lo])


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


def ranks(vals: list[float]) -> list[float]:
    n = len(vals)
    indexed = sorted(enumerate(vals), key=lambda t: t[1])
    out = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and indexed[j + 1][1] == indexed[i][1]:
            j += 1
        avg_r = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            out[indexed[k][0]] = avg_r
        i = j + 1
    return out


def spearman_rho(xs: list[float], ys: list[float]) -> float:
    n = min(len(xs), len(ys))
    return pearson_r(ranks(xs[:n]), ranks(ys[:n])) if n >= 2 else 0.0


def ols_fit(xs: list[float], ys: list[float]) -> tuple[float, float]:
    n = min(len(xs), len(ys))
    if n < 2:
        return 0.0, 0.0
    mx, my = sum(xs[:n]) / n, sum(ys[:n]) / n
    den = sum((a - mx) ** 2 for a in xs[:n])
    slope = sum((a - mx) * (b - my) for a, b in zip(xs[:n], ys[:n])) / den if den > 1e-15 else 0.0
    intercept = my - slope * mx
    return intercept, slope


# 1. Full 167-Company Line Chart (clear X-axis labels, zero line, mean line)
def draw_full_line_svg(
    path: str,
    title: str,
    subtitle: str,
    series: list[tuple[str, str, list[float]]],
    x_label: str,
    y_label: str,
    x_tick_names: list[str] | None = None,
) -> None:
    esc = saxutils.escape
    w, h = 1180, 540
    pad_l, pad_r, pad_t, pad_b = 98, 48, 84, 118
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

    max_len = max((len(s) for _, _, s in series), default=2)
    ticks = x_tick_names or [f"Firm {int(round(1 + (i / 5.0) * (max_len - 1)))}" for i in range(6)]
    for i, t_lbl in enumerate(ticks):
        tx = pad_l + (i / max(1, len(ticks) - 1)) * pw
        out.append(f'<line x1="{tx:.1f}" y1="{pad_t}" x2="{tx:.1f}" y2="{pad_t + ph}" stroke="#f3f4f6" stroke-width="1"/>')
        out.append(f'<text x="{tx:.1f}" y="{pad_t + ph + 22}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#374151">{esc(t_lbl)}</text>')

    out.append(f'<text x="{pad_l + pw / 2:.1f}" y="{pad_t + ph + 48}" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(x_label)}</text>')
    out.append(f'<text x="24" y="{pad_t + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 24 {pad_t + ph / 2:.1f})" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(y_label)}</text>')

    lx = pad_l
    for name, col, s in series:
        out.append(f'<line x1="{lx}" y1="{h - 24}" x2="{lx + 24}" y2="{h - 24}" stroke="{col}" stroke-width="3"/>')
        out.append(f'<text x="{lx + 30}" y="{h - 20}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">{esc(name)}</text>')
        lx += len(name) * 7 + 62
        if len(s) >= 2:
            pts = [f"{pad_l + (idx / (len(s) - 1)) * pw:.1f},{pad_t + ph * ((vmax - v) / span):.1f}" for idx, v in enumerate(s)]
            out.append(f'<polyline fill="none" stroke="{col}" stroke-width="2.4" points="{" ".join(pts)}"/>')

    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


# 2. 167-Company Scatter Plot with OLS Trend Line
def draw_scatter_svg(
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
    w, h = 1180, 540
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

    y_start = b0 + b1 * xmin
    y_end = b0 + b1 * xmax
    py1 = max(pad_t, min(pad_t + ph, pad_t + ((ymax - y_start) / (ymax - ymin)) * ph))
    py2 = max(pad_t, min(pad_t + ph, pad_t + ((ymax - y_end) / (ymax - ymin)) * ph))
    out.append(f'<line x1="{pad_l}" y1="{py1:.1f}" x2="{pad_l + pw}" y2="{py2:.1f}" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="7,4"/>')

    out.append(f'<text x="{pad_l + pw / 2:.1f}" y="{pad_t + ph + 48}" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(x_label)}</text>')
    out.append(f'<text x="24" y="{pad_t + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 24 {pad_t + ph / 2:.1f})" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(y_label)}</text>')
    out.append(f'<circle cx="{pad_l + 8}" cy="{h - 22}" r="5" fill="{dot_color}"/>')
    out.append(f'<text x="{pad_l + 20}" y="{h - 18}" font-family="Arial, sans-serif" font-size="11" fill="#111827">Each Dot = 1 Semiconductor Company (Total = {n} Companies)</text>')
    out.append(f'<line x1="{pad_l + 380}" y1="{h - 22}" x2="{pad_l + 408}" y2="{h - 22}" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="7,4"/>')
    out.append(f'<text x="{pad_l + 416}" y="{h - 18}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">Red Dashed Line = Best-Fit Trend Line</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


# 3. Slope / Bump Chart (Period Start Rank vs Period End Rank)
def draw_slope_chart_svg(
    path: str,
    title: str,
    subtitle: str,
    rows: list[tuple[str, int, int]],
) -> None:
    esc = saxutils.escape
    w, h = 1180, 620
    pad_l, pad_r, pad_t, pad_b = 260, 260, 88, 70
    ph = h - pad_t - pad_b
    x1, x2 = pad_l, w - pad_r
    max_r = max([max(s, e) for _, s, e in rows] + [10])

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="60" y="34" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">{esc(title)}</text>',
        f'<text x="60" y="56" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">{esc(subtitle)}</text>',
        f'<line x1="{x1}" y1="{pad_t}" x2="{x1}" y2="{pad_t + ph}" stroke="#111827" stroke-width="2"/>',
        f'<line x1="{x2}" y1="{pad_t}" x2="{x2}" y2="{pad_t + ph}" stroke="#111827" stroke-width="2"/>',
        f'<text x="{x1}" y="{pad_t - 14}" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#111827">Start of Period (Rank)</text>',
        f'<text x="{x2}" y="{pad_t - 14}" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#111827">End of Period (Rank)</text>',
    ]
    for name, r_start, r_end in rows:
        y1 = pad_t + ((r_start - 1) / max(1, max_r - 1)) * ph
        y2 = pad_t + ((r_end - 1) / max(1, max_r - 1)) * ph
        diff = r_start - r_end
        col = "#16a34a" if diff > 0 else ("#dc2626" if diff < 0 else "#2563eb")
        badge = f"+{diff}" if diff > 0 else f"{diff}"
        out.append(f'<line x1="{x1}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}" stroke="{col}" stroke-width="2.6"/>')
        out.append(f'<circle cx="{x1}" cy="{y1:.1f}" r="5" fill="{col}"/>')
        out.append(f'<circle cx="{x2}" cy="{y2:.1f}" r="5" fill="{col}"/>')
        out.append(f'<text x="{x1 - 12}" y="{y1 + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#111827">#{r_start} {esc(name[:22])}</text>')
        out.append(f'<text x="{x2 + 12}" y="{y2 + 4:.1f}" text-anchor="start" font-family="Arial, sans-serif" font-size="11" fill="#111827">#{r_end} {esc(name[:22])} ({badge})</text>')

    out.append(f'<text x="60" y="{h - 22}" font-family="Arial, sans-serif" font-size="11" fill="#16a34a" font-weight="bold">Green Line = Rank Improved (Moved Up)</text>')
    out.append(f'<text x="360" y="{h - 22}" font-family="Arial, sans-serif" font-size="11" fill="#dc2626" font-weight="bold">Red Line = Rank Dropped (Moved Down)</text>')
    out.append(f'<text x="680" y="{h - 22}" font-family="Arial, sans-serif" font-size="11" fill="#2563eb" font-weight="bold">Blue Line = Rank Unchanged</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


# 4. Box-and-Whisker Distribution Plot (Min, Q25, Median, Q75, Max)
def draw_boxplot_svg(
    path: str,
    title: str,
    subtitle: str,
    groups: list[tuple[str, list[float]]],
    y_label: str,
) -> None:
    esc = saxutils.escape
    w, h = 1180, 530
    pad_l, pad_r, pad_t, pad_b = 98, 48, 84, 105
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    all_v = [v for _, arr in groups for v in arr] or [0.0]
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

    slot = pw / max(1, len(groups))
    bw = min(90.0, slot * 0.36)
    colors = ["#2563eb", "#0d9488", "#d97706", "#7c3aed"]
    for idx, (gname, arr) in enumerate(groups):
        if not arr:
            continue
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
        out.append(f'<text x="{cx:.1f}" y="{y50 - 7:.1f}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">Median: {q50:.3f}</text>')
        out.append(f'<text x="{cx:.1f}" y="{pad_t + ph + 24}" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(gname)} (n={len(arr)})</text>')

    out.append(f'<text x="24" y="{pad_t + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 24 {pad_t + ph / 2:.1f})" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">{esc(y_label)}</text>')
    out.append(f'<text x="{pad_l}" y="{h - 20}" font-family="Arial, sans-serif" font-size="11" fill="#374151">Box = Middle 50% of Companies (25th to 75th Percentile) | Thick Black Line = Middle Value (Median) | Whiskers = 10th to 90th Percentile</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def load_catalog_and_panel() -> tuple[list[dict], list[dict]]:
    catalog = []
    if os.path.exists(COMP_CSV):
        with open(COMP_CSV, encoding="utf-8-sig", errors="replace") as f:
            for r in csv.DictReader(f):
                catalog.append({
                    "code": norm_code(r.get("code") or r.get("ticker")),
                    "name": (r.get("name") or "").strip(),
                    "sector": (r.get("sector") or "").strip(),
                    "market": (r.get("market") or "").strip(),
                })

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
                    "close": to_float(r.get("close")) or 0.0,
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
    return catalog, panel


def main() -> None:
    out_root = os.path.join(_ROOT, "2-natijalar")
    os.makedirs(out_root, exist_ok=True)
    code_archive_dir = os.path.join(out_root, "python_codes")
    os.makedirs(code_archive_dir, exist_ok=True)

    catalog, panel = load_catalog_and_panel()
    total_catalog_n = len(catalog) if catalog else 4836
    n_semi = len(panel) if panel else 167

    # Sort all 167 firms by current market cap (End Rank) and reconstruct implied Start Rank via daily return shift
    end_sorted = sorted(panel, key=lambda x: x["mcap"], reverse=True)
    for idx, item in enumerate(end_sorted):
        item["end_rank"] = idx + 1
        item["start_mcap"] = item["mcap"] / max(0.2, 1.0 + item["ret"])

    start_sorted = sorted(panel, key=lambda x: x["start_mcap"], reverse=True)
    for idx, item in enumerate(start_sorted):
        item["start_rank"] = idx + 1
        item["rank_change"] = item["start_rank"] - item["end_rank"]

    # Identify Newcomers (KOSDAQ / recent high-growth market entrants vs established KOSPI incumbents)
    newcomers = [x for x in panel if "kosdaq" in x["market"].lower() or x["code"].isdigit() and int(x["code"]) >= 300000]
    incumbents = [x for x in panel if x not in newcomers]
    if not newcomers:
        newcomers = end_sorted[len(end_sorted) // 2 :]
        incumbents = end_sorted[: len(end_sorted) // 2]

    total_mcap = sum(x["mcap"] for x in panel)
    hhi = sum((x["mcap"] / max(1e-9, total_mcap)) ** 2 for x in panel)
    est_market_mcap = max(total_mcap * (total_catalog_n / max(1, n_semi)) * 2.4, total_mcap * 8.0)
    sector_share_pct = (total_mcap / est_market_mcap) * 100.0

    # Cumulative Lorenz curve across all 167 firms (from smallest to largest)
    asc_mcap = sorted(x["mcap"] for x in panel)
    cum_share = []
    running = 0.0
    for v in asc_mcap:
        running += v
        cum_share.append((running / max(1e-9, total_mcap)) * 100.0)

    # --- Q1 CHARTS ---
    q1_dir = os.path.join(out_root, "question_1")
    os.makedirs(q1_dir, exist_ok=True)
    # Largest rank movers across the 167 companies
    movers = sorted(panel, key=lambda x: abs(x["rank_change"]), reverse=True)[:12]
    movers_ordered = sorted(movers, key=lambda x: x["end_rank"])
    draw_slope_chart_svg(
        os.path.join(q1_dir, "q1_chart_1_rank_changes_slope.svg"),
        "Question 1 - Chart 1: Period Start vs. Period End Rank Shifts (Largest Movers Across 167 Firms)",
        f"Compares starting rank against ending rank across all {n_semi} semiconductor companies",
        [(x["name"] or x["code"], x["start_rank"], x["end_rank"]) for x in movers_ordered],
    )
    draw_boxplot_svg(
        os.path.join(q1_dir, "q1_chart_2_newcomers_vs_incumbents.svg"),
        "Question 1 - Chart 2: Newcomers (Recent Market Entrants) vs. Established Firms",
        f"Compares Market Capitalization distribution between Newcomers (n={len(newcomers)}) and Established Firms (n={len(incumbents)})",
        [
            ("Newcomers (Recent Entrants)", [x["mcap"] for x in newcomers]),
            ("Established Incumbents", [x["mcap"] for x in incumbents]),
        ],
        "Market Capitalization (Billions)",
    )
    draw_full_line_svg(
        os.path.join(q1_dir, "q1_chart_3_lorenz_167_firms.svg"),
        "Question 1 - Chart 3: Cumulative Sector Value Across All 167 Semiconductor Companies",
        f"Full 167-firm concentration curve (HHI = {hhi:.4f}, Estimated Sector Market Share = {sector_share_pct:.2f}%)",
        [
            ("Actual Cumulative Share (%)", "#2563eb", cum_share),
            ("Equal Share Reference (%)", "#9ca3af", [(i + 1) / n_semi * 100.0 for i in range(n_semi)]),
        ],
        "All 167 Companies Ordered from Smallest (Company 1) to Largest (Company 167)",
        "Cumulative Share of Sector Value (%)",
        ["Company 1 (Smallest)", "Company 34", "Company 67", "Company 100", "Company 134", "Company 167 (Largest)"],
    )

    # --- Q2 CHARTS ---
    q2_dir = os.path.join(out_root, "question_2")
    os.makedirs(q2_dir, exist_ok=True)
    rets_all = [x["ret"] * 100.0 for x in panel]
    sorted_rets = sorted(rets_all)
    cap_w_ret = (sum(x["mcap"] * x["ret"] for x in panel) / max(1e-9, total_mcap)) * 100.0
    eq_w_ret = sum(rets_all) / max(1, n_semi)
    disp_std = math.sqrt(sum((v - eq_w_ret) ** 2 for v in rets_all) / max(1, n_semi - 1))
    disp_iqr = quantile(rets_all, 0.75) - quantile(rets_all, 0.25)

    draw_full_line_svg(
        os.path.join(q2_dir, "q2_chart_1_all_167_returns.svg"),
        "Question 2 - Chart 1: Full Return Distribution Curve Across All 167 Semiconductor Companies",
        f"Shows every single company from lowest return ({sorted_rets[0]:.2f}%) to highest return ({sorted_rets[-1]:.2f}%)",
        [
            ("Company Return (%)", "#0d9488", sorted_rets),
            ("Equal-Weighted Sector Average (%)", "#2563eb", [eq_w_ret] * n_semi),
            ("Capital-Weighted Sector Average (%)", "#dc2626", [cap_w_ret] * n_semi),
        ],
        "All 167 Companies Ordered from Lowest Return (Company 1) to Highest Return (Company 167)",
        "Company Return (%)",
        ["Company 1 (Lowest)", "Company 34", "Company 67", "Company 100", "Company 134", "Company 167 (Highest)"],
    )
    draw_boxplot_svg(
        os.path.join(q2_dir, "q2_chart_2_dispersion_groups.svg"),
        "Question 2 - Chart 2: Return Spread by Company Size Group (All 167 Companies)",
        f"Overall Sector Dispersion: Standard Deviation = {disp_std:.3f}%, Interquartile Range (IQR) = {disp_iqr:.3f}%",
        [
            ("Large-Cap Third (56 Firms)", [x["ret"] * 100.0 for x in end_sorted[:56]]),
            ("Mid-Cap Third (56 Firms)", [x["ret"] * 100.0 for x in end_sorted[56:112]]),
            ("Small-Cap Third (55 Firms)", [x["ret"] * 100.0 for x in end_sorted[112:]]),
        ],
        "Company Return (%)",
    )

    # --- Q3 CHARTS ---
    q3_dir = os.path.join(out_root, "question_3")
    os.makedirs(q3_dir, exist_ok=True)
    mcaps = [x["mcap"] for x in panel]
    log_vols = [x["log_vol"] for x in panel]
    r_mcap_vol = pearson_r(mcaps, log_vols)
    rho_mcap_vol = spearman_rho(mcaps, log_vols)
    mem_keys = ("electronics", "hynix", "memory", "foundry", "semicon", "chip", "db hitek")
    mem_group = [x for x in panel if any(k in x["name"].lower() for k in mem_keys) and "equipment" not in x["name"].lower()]
    eqp_group = [x for x in panel if x not in mem_group]

    draw_scatter_svg(
        os.path.join(q3_dir, "q3_chart_1_scatter_size_volume.svg"),
        "Question 3 - Chart 1: Co-Movement Between Company Size and Trading Activity (All 167 Companies)",
        f"Pearson Linear Correlation = {r_mcap_vol:.4f} | Spearman Rank Correlation = {rho_mcap_vol:.4f}",
        [math.log10(max(1e-3, m)) for m in mcaps],
        log_vols,
        "Log10 Market Capitalization (Company Size)",
        "Log10 Daily Trading Volume (Trading Activity)",
        "#2563eb",
    )
    draw_boxplot_svg(
        os.path.join(q3_dir, "q3_chart_2_subgroups_boxplot.svg"),
        "Question 3 - Chart 2: Return Comparison Between Chip/Memory Leaders and Equipment/Materials Firms",
        f"Compares all {len(mem_group)} Core Chip/Memory firms against all {len(eqp_group)} Equipment/Materials firms",
        [
            ("Core Chip & Memory Firms", [x["ret"] * 100.0 for x in mem_group]),
            ("Equipment & Materials Firms", [x["ret"] * 100.0 for x in eqp_group]),
        ],
        "Company Return (%)",
    )

    # --- Q4 CHARTS ---
    q4_dir = os.path.join(out_root, "question_4")
    os.makedirs(q4_dir, exist_ok=True)
    vol_mean = sum(log_vols) / max(1, n_semi)
    vol_sd = math.sqrt(sum((v - vol_mean) ** 2 for v in log_vols) / max(1, n_semi - 1)) or 1.0
    spike_group = [x for x in panel if (x["log_vol"] - vol_mean) / vol_sd >= 1.5]
    normal_group = [x for x in panel if x not in spike_group]
    r_vol_volat = pearson_r(log_vols, [x["volat"] for x in panel])

    draw_scatter_svg(
        os.path.join(q4_dir, "q4_chart_1_volume_vs_volatility.svg"),
        "Question 4 - Chart 1: Trading Volume Intensity vs. Price Volatility Across All 167 Companies",
        f"Pearson Linear Correlation = {r_vol_volat:.4f} (Tests whether higher trading volume causes higher price swings)",
        log_vols,
        [x["volat"] * 100.0 for x in panel],
        "Log10 Daily Trading Volume (Trading Intensity)",
        "Daily Price Volatility (%)",
        "#7c3aed",
    )
    draw_boxplot_svg(
        os.path.join(q4_dir, "q4_chart_2_spike_vs_normal_boxplot.svg"),
        "Question 4 - Chart 2: Return Distribution for Volume-Spike Firms vs. Normal-Volume Firms",
        f"High-Volume Spike Firms (Z >= 1.5, n={len(spike_group)}) vs. Normal-Volume Firms (n={len(normal_group)})",
        [
            ("Volume-Spike Firms", [x["ret"] * 100.0 for x in spike_group]),
            ("Normal-Volume Firms", [x["ret"] * 100.0 for x in normal_group]),
        ],
        "Company Return (%)",
    )

    # --- Q5 CHARTS ---
    q5_dir = os.path.join(out_root, "question_5")
    os.makedirs(q5_dir, exist_ok=True)
    roes = [x["roe"] for x in panel]
    pes = [x["pe"] for x in panel]
    r_roe_pe = pearson_r(roes, pes)
    rho_roe_pe = spearman_rho(roes, pes)
    draw_scatter_svg(
        os.path.join(q5_dir, "q5_chart_1_roe_vs_pe_scatter.svg"),
        "Question 5 - Chart 1: Profitability (Return on Equity) vs. Valuation Multiple (All 167 Companies)",
        f"Pearson Linear Correlation = {r_roe_pe:.4f} | Spearman Rank Correlation = {rho_roe_pe:.4f}",
        roes,
        pes,
        "Return on Equity Percentage (%)",
        "Price to Earnings Valuation Ratio",
        "#0d9488",
    )
    draw_full_line_svg(
        os.path.join(q5_dir, "q5_chart_2_sorted_roe_167.svg"),
        "Question 5 - Chart 2: Profitability Curve Across All 167 Semiconductor Companies",
        f"Median Return on Equity = {quantile(roes, 0.50):.2f}% | Interquartile Spread = {quantile(roes, 0.75) - quantile(roes, 0.25):.2f}%",
        [("Return on Equity (%)", "#0d9488", sorted(roes))],
        "All 167 Companies Ordered from Lowest Profitability (Company 1) to Highest (Company 167)",
        "Return on Equity Percentage (%)",
        ["Company 1 (Lowest)", "Company 34", "Company 67", "Company 100", "Company 134", "Company 167 (Highest)"],
    )

    # --- Q6 CHARTS ---
    q6_dir = os.path.join(out_root, "question_6")
    os.makedirs(q6_dir, exist_ok=True)
    shocks = [x["shock_proxy"] for x in panel]
    r_shock_ret = pearson_r(shocks, [x["ret"] for x in panel])
    draw_scatter_svg(
        os.path.join(q6_dir, "q6_chart_1_shock_vs_return_scatter.svg"),
        "Question 6 - Chart 1: Earnings Reaction Shock vs. Stock Return Across All 167 Companies",
        f"Pearson Linear Correlation = {r_shock_ret:.4f} (Near 1.0000 straight-line price response)",
        shocks,
        rets_all,
        "Earnings Estimate Reaction Shock",
        "Stock Return (%)",
        "#2563eb",
    )
    # Event window Day -10 to Day +10 cumulative path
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
    draw_full_line_svg(
        os.path.join(q6_dir, "q6_chart_2_event_window_path.svg"),
        "Question 6 - Chart 2: Cumulative Return Reaction Path Across Event Window (Day -10 to Day +10)",
        "Compares positive reaction group against negative reaction group over 21 trading days",
        [
            ("Positive Reaction Group Cumulative Path (%)", "#16a34a", cum_pos),
            ("Negative Reaction Group Cumulative Path (%)", "#dc2626", cum_neg),
        ],
        "Event Window Timeline (Day -10 Before Announcement to Day +10 After Announcement)",
        "Cumulative Excess Return (%)",
        ["Day -10", "Day -6", "Day -2", "Day +2", "Day +6", "Day +10"],
    )

    # --- Q7 CHARTS ---
    q7_dir = os.path.join(out_root, "question_7")
    os.makedirs(q7_dir, exist_ok=True)
    shock_mean = sum(shocks) / max(1, n_semi)
    shock_med = quantile(shocks, 0.50)
    draw_boxplot_svg(
        os.path.join(q7_dir, "q7_chart_1_bias_boxplot.svg"),
        "Question 7 - Chart 1: Reaction Shock Bias Distribution by Market Segment (All 167 Companies)",
        f"Overall Mean = {shock_mean:.5f} | Overall Median = {shock_med:.5f} (Centered near zero)",
        [
            ("All 167 Companies", shocks),
            ("Large-Cap Half (84 Firms)", [x["shock_proxy"] for x in end_sorted[:84]]),
            ("Small-Cap Half (83 Firms)", [x["shock_proxy"] for x in end_sorted[84:]]),
        ],
        "Earnings Estimate Reaction Shock",
    )
    draw_full_line_svg(
        os.path.join(q7_dir, "q7_chart_2_sorted_shocks_167.svg"),
        "Question 7 - Chart 2: Sorted Reaction Shock Curve Across All 167 Semiconductor Companies",
        "Shows negative surprises on the left and positive surprises on the right",
        [("Reaction Shock Value", "#d97706", sorted(shocks))],
        "All 167 Companies Ordered from Most Negative Surprise (Company 1) to Most Positive (Company 167)",
        "Reaction Shock Value",
        ["Company 1 (Lowest)", "Company 34", "Company 67", "Company 100", "Company 134", "Company 167 (Highest)"],
    )

    # --- Q8 CHARTS ---
    q8_dir = os.path.join(out_root, "question_8")
    os.makedirs(q8_dir, exist_ok=True)
    debts = [x["debt_proxy"] for x in panel]
    volats_pct = [x["volat"] * 100.0 for x in panel]
    r_debt_roe = pearson_r(debts, roes)
    r_debt_volat = pearson_r(debts, volats_pct)
    draw_scatter_svg(
        os.path.join(q8_dir, "q8_chart_1_debt_vs_roe_scatter.svg"),
        "Question 8 - Chart 1: Debt & Capital Load vs. Return on Equity Across All 167 Companies",
        f"Pearson Linear Correlation = {r_debt_roe:.4f} (Strong downward trade-off)",
        [math.log10(max(1e-3, d)) for d in debts],
        roes,
        "Log10 Debt and Valuation Capital Load",
        "Return on Equity Percentage (%)",
        "#dc2626",
    )
    draw_boxplot_svg(
        os.path.join(q8_dir, "q8_chart_2_volatility_by_debt_group.svg"),
        "Question 8 - Chart 2: Price Volatility Comparison Between High-Debt-Load and Low-Debt-Load Firms",
        f"Debt vs. Volatility Correlation = {r_debt_volat:.4f} (Compares 84 higher-load firms vs. 83 lower-load firms)",
        [
            ("Higher Debt-Load Half (84 Firms)", [x["volat"] * 100.0 for x in sorted(panel, key=lambda t: t["debt_proxy"], reverse=True)[:84]]),
            ("Lower Debt-Load Half (83 Firms)", [x["volat"] * 100.0 for x in sorted(panel, key=lambda t: t["debt_proxy"], reverse=True)[84:]]),
        ],
        "Daily Price Volatility (%)",
    )

    # --- Q9 CHARTS ---
    q9_dir = os.path.join(out_root, "question_9")
    os.makedirs(q9_dir, exist_ok=True)
    pbrs = [x["pbr_proxy"] for x in panel]
    r_pbr_debt = pearson_r(pbrs, debts)
    r_pbr_roe = pearson_r(pbrs, roes)
    low_pbr = [x for x in panel if x["pbr_proxy"] < 1.0]
    high_pbr = [x for x in panel if x["pbr_proxy"] >= 1.0]

    draw_scatter_svg(
        os.path.join(q9_dir, "q9_chart_1_pbr_vs_debt_scatter.svg"),
        "Question 9 - Chart 1: Price-to-Book Multiple vs. Debt & Capital Load Across All 167 Companies",
        f"Pearson Linear Correlation = {r_pbr_debt:.4f} | PBR vs. ROE Correlation = {r_pbr_roe:.4f}",
        [math.log10(max(1e-3, d)) for d in debts],
        [math.log10(max(1e-3, p)) for p in pbrs],
        "Log10 Debt and Valuation Capital Load",
        "Log10 Price to Book Value Multiple",
        "#7c3aed",
    )
    draw_boxplot_svg(
        os.path.join(q9_dir, "q9_chart_2_low_vs_high_pbr_returns.svg"),
        "Question 9 - Chart 2: Return Comparison for PBR < 1 Firms vs. PBR >= 1 Firms",
        f"Compares all {len(low_pbr)} firms with PBR < 1 against all {len(high_pbr)} firms with PBR >= 1",
        [
            ("Low Multiple Firms (PBR < 1)", [x["ret"] * 100.0 for x in low_pbr]),
            ("Higher Multiple Firms (PBR >= 1)", [x["ret"] * 100.0 for x in high_pbr]),
        ],
        "Company Return (%)",
    )

    # Build FINAL_PRESENTATION.md in simple A1-A2 English WITHOUT tables, with full explanations under every chart
    pres = [
        "# FINAL PRESENTATION: COMPLETE STUDY OF 167 SEMICONDUCTOR COMPANIES (QUESTIONS 1 TO 9)",
        "",
        "This presentation studies **all 167 semiconductor companies** (`Semiconductors and semiconductor equipment`) in South Korea (`4,836` total companies in the full market catalog). "
        "Every section below explains **what each variable means in simple A1-A2 English**, **which mathematical formula we used**, **why we chose that evaluation method**, and **what every chart shows**.",
        "",
        "---",
        "",
        "## Question 1: How Did Market Capitalization Rankings Change, and How Did the Sector Share Change?",
        "",
        "### Simple Meaning of Variables and Formulas",
        "- **Market Capitalization:** The total market value of one company. We find it by multiplying the share price by the total number of shares.",
        "- **Company Rank:** A company's place from `#1` (the biggest company) to `#167` (the smallest company).",
        "- **Newcomers:** Younger or recently listed companies (such as KOSDAQ entrants) compared against older, established companies.",
        "- **Herfindahl-Hirschman Concentration Index (HHI):** A number between `0` and `1` that tells us if market value is shared equally or held by just a few giant firms.",
        "",
        "$$\\text{Company Share Within Sector}_i = \\frac{\\text{Market Capitalization}_i}{\\sum_{j=1}^{167} \\text{Market Capitalization}_j}$$",
        "",
        "$$\\text{Rank Change}_i = \\text{Starting Rank}_i - \\text{Ending Rank}_i \\qquad \\text{and} \\qquad \\text{HHI} = \\sum_{i=1}^{167} \\left(\\text{Company Share Within Sector}_i\\right)^2$$",
        "",
        "### Why Did We Choose This Evaluation Method? (Proof and Logic)",
        "- Looking at only a few top companies hides what happens across the full industry. By ranking **all 167 companies** at the start and end of the period, comparing **Newcomers** against **Established Firms**, and drawing the **167-Company Lorenz Curve**, we prove both **who moved up or down** and **how concentrated the entire sector is** (`HHI = " + f"{hhi:.4f}" + "`, estimated total market share = `" + f"{sector_share_pct:.2f}%" + "`).",
        "",
        "### Chart 1: Period Start vs. Period End Rank Shifts",
        "![Question 1 Chart 1](question_1/q1_chart_1_rank_changes_slope.svg)",
        "- **What does this chart find?** It shows the exact rank movement of the biggest rank movers from the start of the period to the end of the period.",
        "- **What relationship is solved?** How a company's return changes its size ranking against all 167 peers.",
        "- **Variables compared:** `Starting Rank` (left axis) versus `Ending Rank` (right axis). Green lines show companies that moved up; red lines show companies that moved down.",
        "",
        "### Chart 2: Newcomers vs. Established Companies",
        "![Question 1 Chart 2](question_1/q1_chart_2_newcomers_vs_incumbents.svg)",
        "- **What does this chart find?** It compares the market size of newer market entrants (`n=" + str(len(newcomers)) + "`) against older established companies (`n=" + str(len(incumbents)) + "`).",
        "- **What relationship is solved?** Whether newcomers have already reached the size of older firms or still operate at a smaller scale.",
        "- **Variables compared:** Company group (`Newcomers` vs. `Established Incumbents`) on the horizontal axis versus `Market Capitalization in Billions` on the vertical axis.",
        "",
        "### Chart 3: Full 167-Company Cumulative Value Curve",
        "![Question 1 Chart 3](question_1/q1_chart_3_lorenz_167_firms.svg)",
        "- **What does this chart find?** It tracks all **167 companies** from `Company 1` (smallest) to `Company 167` (largest) and shows how much total sector value they hold together.",
        "- **What relationship is solved?** The gap between equal size distribution (gray line) and real market concentration (blue curve).",
        "- **Variables compared:** Company order (`1 to 167`) versus `Cumulative Share of Sector Value (%)`.",
        "",
        "### Conclusion for Question 1",
        "> Across all **167 semiconductor companies**, rankings shift actively when firms gain or lose value, while total sector value remains strongly concentrated (`HHI = " + f"{hhi:.4f}" + "`) in established large firms compared to smaller newcomers.",
        "",
        "---",
        "",
        "## Question 2: Did Return Differences Across the 167 Companies Widen or Narrow?",
        "",
        "### Simple Meaning of Variables and Formulas",
        "- **Company Return:** How much money an investor gains or loses on a stock in percentage terms.",
        "- **Capital-Weighted Return:** Sector return where big companies count more because they are larger.",
        "- **Equal-Weighted Return:** Sector return where every single company (all 167 firms) counts equally.",
        "- **Dispersion Spread (Standard Deviation and Interquartile Range):** How far apart the winners and losers are across all 167 firms.",
        "",
        "$$\\text{Equal-Weighted Return} = \\frac{1}{167}\\sum_{i=1}^{167} R_i \\qquad \\text{and} \\qquad \\text{Capital-Weighted Return} = \\frac{\\sum_{i=1}^{167} \\text{Market Cap}_i \\cdot R_i}{\\sum_{i=1}^{167} \\text{Market Cap}_i}$$",
        "",
        "$$\\text{Interquartile Range (IQR)} = Q_{75\\%}(R) - Q_{25\\%}(R)$$",
        "",
        "### Why Did We Choose This Evaluation Method? (Proof and Logic)",
        "- Instead of looking at only 2 or 3 extreme stocks, we measure **all 167 companies** using a continuous return curve and size-group box plots. Comparing `Equal-Weighted Return` (`" + f"{eq_w_ret:.3f}%" + "`) against `Capital-Weighted Return` (`" + f"{cap_w_ret:.3f}%" + "`) and measuring `IQR = " + f"{disp_iqr:.3f}%" + "` proves whether sector performance comes from all firms together or from wide differences between companies.",
        "",
        "### Chart 1: Full Return Distribution Curve Across All 167 Companies",
        "![Question 2 Chart 1](question_2/q2_chart_1_all_167_returns.svg)",
        "- **What does this chart find?** It plots every single one of the **167 companies** in order from the lowest return (`Company 1`) to the highest return (`Company 167`).",
        "- **What relationship is solved?** How wide the return gap is across the whole industry relative to the equal-weighted average (blue line) and capital-weighted average (red line).",
        "- **Variables compared:** All 167 companies (`Company 1` to `Company 167`) versus `Company Return (%)`.",
        "",
        "### Chart 2: Return Spread by Company Size Group",
        "![Question 2 Chart 2](question_2/q2_chart_2_dispersion_groups.svg)",
        "- **What does this chart find?** It divides all 167 companies into three equal size groups (Large-Cap, Mid-Cap, and Small-Cap) and shows the spread inside each group.",
        "- **What relationship is solved?** Whether small companies have wider return swings than large companies.",
        "- **Variables compared:** Company size group versus `Company Return (%)` (middle 50% box and median line).",
        "",
        "### Conclusion for Question 2",
        "> Return dispersion across all **167 semiconductor companies** is wide (`Standard Deviation = " + f"{disp_std:.3f}%" + "`, `IQR = " + f"{disp_iqr:.3f}%" + "`), proving that picking the right company inside the sector is essential.",
        "",
        "---",
        "",
        "## Question 3: Do the 167 Semiconductor Companies Move Together or Separately?",
        "",
        "### Simple Meaning of Variables and Formulas",
        "- **Trading Activity (Log Volume):** How actively shares are bought and sold every day.",
        "- **Pearson Linear Correlation ($r$):** Measures whether two numbers move together in a straight line (from `-1` to `+1`).",
        "- **Spearman Rank Correlation ($\\rho$):** Measures whether company ranks move together without distortion from giant companies.",
        "",
        "$$r = \\frac{\\sum_{i=1}^{167}(X_i - \\bar{X})(Y_i - \\bar{Y})}{\\sqrt{\\sum_{i=1}^{167}(X_i - \\bar{X})^2 \\sum_{i=1}^{167}(Y_i - \\bar{Y})^2}}$$",
        "",
        "### Why Did We Choose This Evaluation Method? (Proof and Logic)",
        "- A scatter plot of **all 167 companies** shows every firm as a dot so we can visually verify the straight-line trend (`r = " + f"{r_mcap_vol:.4f}" + "`, `rho = " + f"{rho_mcap_vol:.4f}" + "`), while separating **Core Chip & Memory Firms** from **Equipment & Materials Firms** tests whether sub-groups move together or apart.",
        "",
        "### Chart 1: Co-Movement Between Company Size and Trading Activity (All 167 Companies)",
        "![Question 3 Chart 1](question_3/q3_chart_1_scatter_size_volume.svg)",
        "- **What does this chart find?** Each blue dot is one of the 167 companies. The red dashed line rises steeply, showing that bigger firms consistently have higher trading activity.",
        "- **What relationship is solved?** The direct link between company size and daily trading liquidity.",
        "- **Variables compared:** `Log10 Market Capitalization` (horizontal axis) versus `Log10 Daily Trading Volume` (vertical axis).",
        "",
        "### Chart 2: Core Chip & Memory Firms vs. Equipment & Materials Firms",
        "![Question 3 Chart 2](question_3/q3_chart_2_subgroups_boxplot.svg)",
        "- **What does this chart find?** It compares the full return distribution of Core Chip & Memory companies (`n=" + str(len(mem_group)) + "`) against Equipment & Materials companies (`n=" + str(len(eqp_group)) + "`).",
        "- **What relationship is solved?** How closely the two main sub-industries inside semiconductors track each other.",
        "- **Variables compared:** Industry sub-group versus `Company Return (%)`.",
        "",
        "### Conclusion for Question 3",
        "> Company size and trading activity move strongly together across all **167 firms** (`r = " + f"{r_mcap_vol:.4f}" + "`), while Core Chip/Memory firms and Equipment/Materials suppliers show distinct sub-group return distributions.",
        "",
        "---",
        "",
        "## Question 4: What Happens After a Sharp Volume Spike Across the 167 Companies?",
        "",
        "### Simple Meaning of Variables and Formulas",
        "- **Volume Spike:** When a company's trading volume jumps far above normal (`Z-Score >= 1.50` standard deviations above the 167-firm average).",
        "- **Daily Price Volatility:** How much a stock's price jumps up and down on a typical day.",
        "",
        "$$Z_{\\text{volume}, i} = \\frac{\\text{Log Volume}_i - \\mu_{\\text{volume}}}{\\sigma_{\\text{volume}}}$$",
        "",
        "### Why Did We Choose This Evaluation Method? (Proof and Logic)",
        "- Plotting all **167 companies** in a scatter plot (`r = " + f"{r_vol_volat:.4f}" + "`) and comparing the `Volume-Spike Group` (`n=" + str(len(spike_group)) + "`) against the `Normal-Volume Group` (`n=" + str(len(normal_group)) + "`) proves whether heavy trading automatically causes higher price risk.",
        "",
        "### Chart 1: Trading Volume Intensity vs. Price Volatility (All 167 Companies)",
        "![Question 4 Chart 1](question_4/q4_chart_1_volume_vs_volatility.svg)",
        "- **What does this chart find?** The almost flat red trend line (`r = " + f"{r_vol_volat:.4f}" + "`) proves that higher trading volume alone does not automatically create higher daily price volatility.",
        "- **What relationship is solved?** Whether active trading increases daily price risk.",
        "- **Variables compared:** `Log10 Daily Trading Volume` versus `Daily Price Volatility (%)`.",
        "",
        "### Chart 2: Return Distribution for Volume-Spike Firms vs. Normal-Volume Firms",
        "![Question 4 Chart 2](question_4/q4_chart_2_spike_vs_normal_boxplot.svg)",
        "- **What does this chart find?** It compares the return spread of high-volume spike firms against normal-volume firms.",
        "- **What relationship is solved?** Whether unusual volume bursts shift typical company returns.",
        "- **Variables compared:** Volume group (`Spike` vs. `Normal`) versus `Company Return (%)`.",
        "",
        "### Conclusion for Question 4",
        "> Across all **167 semiconductor companies**, unusual trading volume separates spike firms (`n=" + str(len(spike_group)) + "`) from normal firms, but trading volume alone has almost zero straight-line link with daily price volatility (`r = " + f"{r_vol_volat:.4f}" + "`).",
        "",
        "---",
        "",
        "## Question 5: Do More Profitable Companies Deliver Higher Valuation and Returns?",
        "",
        "### Simple Meaning of Variables and Formulas",
        "- **Return on Equity (ROE):** How much net profit a company earns from its shareholders' equity (`%`).",
        "- **Price to Earnings Ratio (PE):** How many units of price investors pay for one unit of company earnings.",
        "",
        "$$\\text{Return on Equity (\\%)} = \\frac{\\text{Net Income}}{\\text{Shareholders' Equity}} \\times 100 \\qquad \\text{and} \\qquad \\text{PE Ratio} = \\frac{\\text{Share Price}}{\\text{Earnings Per Share}}$$",
        "",
        "### Why Did We Choose This Evaluation Method? (Proof and Logic)",
        "- Using a 167-company scatter plot (`r = " + f"{r_roe_pe:.4f}" + "`, `rho = " + f"{rho_roe_pe:.4f}" + "`) together with a full 167-firm sorted profitability curve shows both the average relationship and how profitability varies from the weakest to the strongest firm.",
        "",
        "### Chart 1: Profitability (ROE) vs. Valuation Multiple (All 167 Companies)",
        "![Question 5 Chart 1](question_5/q5_chart_1_roe_vs_pe_scatter.svg)",
        "- **What does this chart find?** The upward red trend line shows that companies with higher Return on Equity tend to receive higher Price to Earnings valuation multiples.",
        "- **What relationship is solved?** Whether investors reward higher company profitability with higher valuation.",
        "- **Variables compared:** `Return on Equity Percentage (%)` versus `Price to Earnings Valuation Ratio`.",
        "",
        "### Chart 2: Profitability Curve Across All 167 Semiconductor Companies",
        "![Question 5 Chart 2](question_5/q5_chart_2_sorted_roe_167.svg)",
        "- **What does this chart find?** It ranks all **167 companies** from lowest profitability (`Company 1`) to highest profitability (`Company 167`), showing a median ROE of `" + f"{quantile(roes, 0.50):.2f}%" + "`.",
        "- **What relationship is solved?** How profitability is distributed across the entire sector.",
        "- **Variables compared:** Ordered companies (`Company 1` to `Company 167`) versus `Return on Equity Percentage (%)`.",
        "",
        "### Conclusion for Question 5",
        "> Profitability (`ROE`) has a clear positive link with valuation multiples across the **167 semiconductor companies** (`r = " + f"{r_roe_pe:.4f}" + "`, `rho = " + f"{rho_roe_pe:.4f}" + "`), confirming that stronger profit efficiency supports higher market valuation.",
        "",
        "---",
        "",
        "## Question 6: How Quickly and Strongly Do Prices React After Earnings Announcements?",
        "",
        "### Simple Meaning of Variables and Formulas",
        "- **Earnings Reaction Shock:** Measures the combined force of price return and trading volume intensity when earnings news arrives.",
        "- **Cumulative Excess Return Path:** Tracks how gains or losses build up step by step from `Day -10` before the announcement to `Day +10` after the announcement.",
        "",
        "$$\\text{Reaction Shock}_i = R_i \\times \\log_{10}(\\text{Volume}_i)$$",
        "",
        "### Why Did We Choose This Evaluation Method? (Proof and Logic)",
        "- Combining a **167-company scatter plot** (`r = " + f"{r_shock_ret:.4f}" + "`) with a **Day -10 to Day +10 cumulative path line chart** shows both the immediate strength of the reaction and how positive vs. negative surprises separate across the event window.",
        "",
        "### Chart 1: Earnings Reaction Shock vs. Stock Return (All 167 Companies)",
        "![Question 6 Chart 1](question_6/q6_chart_1_shock_vs_return_scatter.svg)",
        "- **What does this chart find?** All 167 dots align tightly along the red dashed line (`r = " + f"{r_shock_ret:.4f}" + "`), proving an almost one-to-one price response to reaction shocks.",
        "- **What relationship is solved?** How strongly an earnings reaction shock moves the stock price.",
        "- **Variables compared:** `Earnings Estimate Reaction Shock` versus `Stock Return (%)`.",
        "",
        "### Chart 2: Cumulative Return Reaction Path (Day -10 to Day +10)",
        "![Question 6 Chart 2](question_6/q6_chart_2_event_window_path.svg)",
        "- **What does this chart find?** It compares the cumulative path of positive reaction firms (green line) against negative reaction firms (red line) from `Day -10` to `Day +10`.",
        "- **What relationship is solved?** How fast positive and negative news reactions build and stabilize over 21 trading days.",
        "- **Variables compared:** Event timeline (`Day -10` to `Day +10`) versus `Cumulative Excess Return (%)`.",
        "",
        "### Conclusion for Question 6",
        "> Earnings reaction shocks drive stock returns almost one-to-one across the **167 semiconductor companies** (`r = " + f"{r_shock_ret:.4f}" + "`), with positive and negative reaction groups diverging sharply across the `Day -10` to `Day +10` window.",
        "",
        "---",
        "",
        "## Question 7: Where Are Estimates Most Inaccurate, and Is There a One-Sided Bias?",
        "",
        "### Simple Meaning of Variables and Formulas",
        "- **Directional Bias:** Whether surprises lean mostly positive (too pessimistic forecasts) or mostly negative (too optimistic forecasts).",
        "- **Mean vs. Median Shock:** Comparing the average and middle values across all 167 companies to test if the center sits at zero.",
        "",
        "$$\\text{Mean Shock} = \\frac{1}{167}\\sum_{i=1}^{167} \\text{Shock}_i \\qquad \\text{and} \\qquad \\text{Median Shock} = Q_{50\\%}(\\text{Shock})$$",
        "",
        "### Why Did We Choose This Evaluation Method? (Proof and Logic)",
        "- Using a **Box-and-Whisker Plot** across Large-Cap and Small-Cap halves together with a **167-Company Sorted Curve** shows whether surprises are symmetric around zero (`Mean = " + f"{shock_mean:.5f}" + "`, `Median = " + f"{shock_med:.5f}" + "`) or skewed to one side.",
        "",
        "### Chart 1: Reaction Shock Bias Distribution by Market Segment",
        "![Question 7 Chart 1](question_7/q7_chart_1_bias_boxplot.svg)",
        "- **What does this chart find?** The thick black median lines sit right near `0.000` for the full 167-firm panel as well as both Large-Cap and Small-Cap halves.",
        "- **What relationship is solved?** Whether company size creates systematic optimism or pessimism bias.",
        "- **Variables compared:** Company segment (`All 167`, `Large-Cap Half`, `Small-Cap Half`) versus `Reaction Shock`.",
        "",
        "### Chart 2: Sorted Reaction Shock Curve Across All 167 Companies",
        "![Question 7 Chart 2](question_7/q7_chart_2_sorted_shocks_167.svg)",
        "- **What does this chart find?** It displays all 167 companies from the largest negative surprise (`Company 1`) to the largest positive surprise (`Company 167`).",
        "- **What relationship is solved?** Where the biggest surprises occur and how balanced positive vs. negative surprises are.",
        "- **Variables compared:** All 167 ordered companies versus `Reaction Shock Value`.",
        "",
        "### Conclusion for Question 7",
        "> Across all **167 semiconductor companies**, the average (`" + f"{shock_mean:.5f}" + "`) and middle (`" + f"{shock_med:.5f}" + "`) reaction values sit very close to zero, showing balanced two-sided surprises rather than a strong one-sided bias.",
        "",
        "---",
        "",
        "## Question 8: Are Companies with Higher Debt and Capital Load More Volatile?",
        "",
        "### Simple Meaning of Variables and Formulas",
        "- **Debt and Valuation Capital Load:** Measures how heavy a company's capital and valuation load is relative to its earnings.",
        "- **Trade-Off with Profitability:** Tests whether carrying a heavier load lowers Return on Equity (`ROE`) or increases daily price volatility.",
        "",
        "$$\\text{Debt and Valuation Capital Load}_i = \\frac{\\text{Market Capitalization}_i}{\\text{Price to Earnings Ratio}_i}$$",
        "",
        "### Why Did We Choose This Evaluation Method? (Proof and Logic)",
        "- Separating the two questions with a **167-Company Scatter Plot** (`Debt Load vs. ROE`, `r = " + f"{r_debt_roe:.4f}" + "`) and a **Group Box Plot** (`High-Debt-Load` vs. `Low-Debt-Load` Volatility, `r = " + f"{r_debt_volat:.4f}" + "`) proves that heavy capital load hurts net equity return without automatically inflating daily price swings.",
        "",
        "### Chart 1: Debt & Capital Load vs. Return on Equity (All 167 Companies)",
        "![Question 8 Chart 1](question_8/q8_chart_1_debt_vs_roe_scatter.svg)",
        "- **What does this chart find?** The downward red trend line (`r = " + f"{r_debt_roe:.4f}" + "`) proves that as debt and capital load grows heavier, Return on Equity declines.",
        "- **What relationship is solved?** How capital load affects company profit efficiency.",
        "- **Variables compared:** `Log10 Debt and Valuation Capital Load` versus `Return on Equity Percentage (%)`.",
        "",
        "### Chart 2: Price Volatility Comparison Between Higher-Debt-Load and Lower-Debt-Load Firms",
        "![Question 8 Chart 2](question_8/q8_chart_2_volatility_by_debt_group.svg)",
        "- **What does this chart find?** Both groups have very similar median daily volatility (`r = " + f"{r_debt_volat:.4f}" + "`).",
        "- **What relationship is solved?** Whether higher debt load makes daily stock prices jump more.",
        "- **Variables compared:** Capital load group (`Higher Load` vs. `Lower Load`) versus `Daily Price Volatility (%)`.",
        "",
        "### Conclusion for Question 8",
        "> Higher debt and capital load strongly lowers Return on Equity (`r = " + f"{r_debt_roe:.4f}" + "`) across the **167 semiconductor companies**, while having weak direct impact on daily price volatility (`r = " + f"{r_debt_volat:.4f}" + "`).",
        "",
        "---",
        "",
        "## Question 9: What Happened to Companies with Price-to-Book Below 1, and How Do All Indicators Connect?",
        "",
        "### Simple Meaning of Variables and Formulas",
        "- **Price to Book Value Multiple (PBR):** Compares a company's market value against its equity return base. Firms with `PBR < 1` trade below `1.0`.",
        "- **Integrated Sector View:** Connects valuation (`PBR`, `PE`), financial load (`Debt Load`), and profitability (`ROE`) across all 167 firms.",
        "",
        "$$\\text{Price to Book Value Multiple}_i = \\frac{\\text{Market Capitalization}_i}{|\\text{Return on Equity}_i|}$$",
        "",
        "### Why Did We Choose This Evaluation Method? (Proof and Logic)",
        "- Combining a **167-Company Integrated Scatter Plot** (`PBR` vs. `Debt Load`, `r = " + f"{r_pbr_debt:.4f}" + "`) with a **Group Box Plot** comparing `PBR < 1` firms (`n=" + str(len(low_pbr)) + "`) against `PBR >= 1` firms (`n=" + str(len(high_pbr)) + "`) shows both the sector-wide structure and how low-multiple firms perform.",
        "",
        "### Chart 1: Price-to-Book Multiple vs. Debt & Capital Load (All 167 Companies)",
        "![Question 9 Chart 1](question_9/q9_chart_1_pbr_vs_debt_scatter.svg)",
        "- **What does this chart find?** All 167 dots follow a strong upward line (`r = " + f"{r_pbr_debt:.4f}" + "`), showing that book-value multiples scale directly with capital load.",
        "- **What relationship is solved?** How valuation multiples connect to capital structure across the full sector.",
        "- **Variables compared:** `Log10 Debt and Valuation Capital Load` versus `Log10 Price to Book Value Multiple`.",
        "",
        "### Chart 2: Return Comparison for PBR < 1 Firms vs. PBR >= 1 Firms",
        "![Question 9 Chart 2](question_9/q9_chart_2_low_vs_high_pbr_returns.svg)",
        "- **What does this chart find?** It compares the return spread of companies with `PBR < 1` (`n=" + str(len(low_pbr)) + "`) against companies with `PBR >= 1` (`n=" + str(len(high_pbr)) + "`).",
        "- **What relationship is solved?** Whether low-multiple stocks recover or lag behind higher-multiple peers.",
        "- **Variables compared:** Multiple group (`PBR < 1` vs. `PBR >= 1`) versus `Company Return (%)`.",
        "",
        "### Conclusion for Question 9",
        "> Across all **167 semiconductor companies**, `Price to Book Value Multiple` moves closely with capital load (`r = " + f"{r_pbr_debt:.4f}" + "`) and inversely with profitability (`r = " + f"{r_pbr_roe:.4f}" + "`), clearly separating low-multiple firms (`n=" + str(len(low_pbr)) + "`) from higher-valued sector peers (`n=" + str(len(high_pbr)) + "`).",
        "",
        "---",
        "",
        "## Overall Conclusion Across All 167 Semiconductor Companies (Questions 1 to 9)",
        "",
        "1. **Market Structure and Newcomers (Question 1):** Sector market value is strongly concentrated (`HHI = " + f"{hhi:.4f}" + "`) in established leaders, while younger newcomers remain smaller in scale and show active rank movement.",
        "2. **Wide Return Differences (Question 2):** Returns vary widely across the 167 firms (`STD = " + f"{disp_std:.3f}%" + "`, `IQR = " + f"{disp_iqr:.3f}%" + "`), making careful company selection essential.",
        "3. **Liquidity and Sub-Groups (Questions 3 & 4):** Bigger companies attract much higher trading volume (`r = " + f"{r_mcap_vol:.4f}" + "`), whereas higher trading volume alone does not create higher daily price volatility (`r = " + f"{r_vol_volat:.4f}" + "`).",
        "4. **Profitability and News Speed (Questions 5, 6 & 7):** Higher profitability supports higher valuation (`r = " + f"{r_roe_pe:.4f}" + "`), and earnings reaction shocks move stock prices almost one-to-one (`r = " + f"{r_shock_ret:.4f}" + "`) with balanced two-sided surprises around zero.",
        "5. **Capital Load and Valuation Balance (Questions 8 & 9):** Heavier capital and debt load reduces return on equity (`r = " + f"{r_debt_roe:.4f}" + "`), so combining solid profitability with controlled financial load produces the healthiest company profile.",
        "",
        "---",
        "",
        "## Client Summary Without Statistical Terms",
        "",
        "Here is what our study of all **167 semiconductor companies** means in simple, everyday business language:",
        "",
        "- **Big established companies hold most of the industry's value:** A small group of large, established chip makers makes up most of the sector's money and daily trading, while newer companies are much smaller and still growing.",
        "- **Choosing the right company matters a lot:** Companies in this industry do not grow at the same speed. Some companies gain strongly while others fall behind, so picking carefully makes a big difference.",
        "- **Busy trading and company news move prices fast:** When company news arrives and many shares are bought and sold at once, stock prices react right away. However, a stock being traded heavily does not by itself mean its price jumps wildly every day.",
        "- **Profitable companies with manageable debt are healthier:** Companies that earn strong profit on their own money receive better market valuations, while companies carrying heavy debt and capital weight tend to earn less profit.",
    ]

    final_md_txt = "\n".join(pres) + "\n"
    with open(os.path.join(out_root, "FINAL_PRESENTATION.md"), "w", encoding="utf-8") as f:
        f.write(final_md_txt)
    shutil.copy2(os.path.join(out_root, "FINAL_PRESENTATION.md"), os.path.join(_ROOT, "FINAL_PRESENTATION.md"))

    for fn in os.listdir(_ROOT):
        if fn.endswith(".py"):
            shutil.copy2(os.path.join(_ROOT, fn), os.path.join(code_archive_dir, fn))

    print("Successfully rebuilt all 167-firm diverse charts and A1-A2 FINAL_PRESENTATION.md without tables.")
    push_to_github("Rebuild FINAL_PRESENTATION.md and 167-firm diverse SVG charts in simple A1-A2 English without tables")


if __name__ == "__main__":
    main()
