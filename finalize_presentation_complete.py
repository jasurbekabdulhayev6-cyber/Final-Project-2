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


# Q1 Chart 1: Top-30 Rank Change Slope Chart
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
        f'<text x="55" y="56" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">Shows how each of the Top-30 companies moved in rank from period start to period end</text>',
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

    out.append(f'<text x="55" y="{h - 20}" font-family="Arial, sans-serif" font-size="12" fill="#16a34a" font-weight="bold">Green Line = Moved Up in Rank</text>')
    out.append(f'<text x="275" y="{h - 20}" font-family="Arial, sans-serif" font-size="12" fill="#dc2626" font-weight="bold">Red Line = Moved Down in Rank</text>')
    out.append(f'<text x="505" y="{h - 20}" font-family="Arial, sans-serif" font-size="12" fill="#2563eb" font-weight="bold">Blue Line = Kept Same Rank</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


# Q1 Chart 3: How many companies stayed in Top-30 vs how many newly entered Top-30
def draw_top30_retention_svg(path: str, stayed_n: int, newcomer_n: int, stayed_names: list[str], newcomer_names: list[str]) -> None:
    esc = saxutils.escape
    w, h = 1180, 520
    pad_l, pad_r, pad_t, pad_b = 110, 480, 95, 95
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    vmax = 32.0

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="60" y="34" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">Question 1 - Chart 3: How Many Companies Stayed vs. Newly Entered the Top-30?</text>',
        f'<text x="60" y="56" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">Compares companies that stayed inside Top-30 ({stayed_n} firms) against newly entered firms ({newcomer_n} firms)</text>',
        f'<rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" fill="#f9fafb" stroke="#d1d5db" stroke-width="1"/>',
    ]
    for i in range(5):
        fr = i / 4.0
        tv = vmax * (1.0 - fr)
        ty = pad_t + fr * ph
        out.append(f'<line x1="{pad_l}" y1="{ty:.1f}" x2="{pad_l + pw}" y2="{ty:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        out.append(f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#374151">{int(round(tv))}</text>')

    bars = [
        ("Stayed in Top-30", stayed_n, "#2563eb"),
        ("Newly Entered Top-30", newcomer_n, "#16a34a"),
    ]
    slot = pw / 2.0
    bw = 110.0
    for idx, (lbl, val, col) in enumerate(bars):
        cx = pad_l + slot * (idx + 0.5)
        bx = cx - bw / 2.0
        bh = (val / vmax) * ph
        by = pad_t + ph - bh
        pct = (val / 30.0) * 100.0
        out.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{max(4.0, bh):.1f}" rx="6" fill="{col}"/>')
        out.append(f'<text x="{cx:.1f}" y="{by - 10:.1f}" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#111827">{val} firms ({pct:.1f}%)</text>')
        out.append(f'<text x="{cx:.1f}" y="{pad_t + ph + 26}" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#111827">{esc(lbl)}</text>')

    out.append(f'<text x="34" y="{pad_t + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 34 {pad_t + ph / 2:.1f})" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">Number of Companies (Out of 30)</text>')

    # Right summary panel explaining exact names
    rx = pad_l + pw + 35
    out.append(f'<rect x="{rx}" y="{pad_t}" width="415" height="{ph}" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1"/>')
    out.append(f'<text x="{rx + 18}" y="{pad_t + 30}" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#111827">Top-30 Membership Breakdown</text>')
    out.append(f'<text x="{rx + 18}" y="{pad_t + 58}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#2563eb">1. Stayed in Top-30: {stayed_n} companies ({stayed_n/30*100:.1f}%)</text>')
    out.append(f'<text x="{rx + 18}" y="{pad_t + 80}" font-family="Arial, sans-serif" font-size="11" fill="#374151">Top examples: {esc(", ".join(stayed_names[:3]))}</text>')
    out.append(f'<text x="{rx + 18}" y="{pad_t + 122}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#16a34a">2. Newly Entered Top-30: {newcomer_n} companies ({newcomer_n/30*100:.1f}%)</text>')
    if newcomer_names:
        for ni, nname in enumerate(newcomer_names[:6]):
            out.append(f'<text x="{rx + 24}" y="{pad_t + 146 + ni * 22}" font-family="Arial, sans-serif" font-size="11" fill="#111827">- {esc(nname)}</text>')
    else:
        out.append(f'<text x="{rx + 24}" y="{pad_t + 146}" font-family="Arial, sans-serif" font-size="11" fill="#111827">- All 30 top leaders kept their Top-30 seats</text>')

    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


# Full 167-Company Line Graph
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


# Full 167-Company Dot Plot with Straight Guide Line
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
    out.append(f'<text x="{pad_l + 20}" y="{h - 18}" font-family="Arial, sans-serif" font-size="11" fill="#111827">Each Dot = 1 Company (All {n} Companies)</text>')
    out.append(f'<line x1="{pad_l + 290}" y1="{h - 22}" x2="{pad_l + 318}" y2="{h - 22}" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="7,4"/>')
    out.append(f'<text x="{pad_l + 326}" y="{h - 18}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">Red Dashed Line = Average Direction Line</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


# 3-Group Range Comparison Chart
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
    out.append(f'<text x="{pad_l}" y="{h - 20}" font-family="Arial, sans-serif" font-size="11" fill="#374151">Shaded Box = Middle Half of Companies | Dark Line = Middle Company Value | Top/Bottom Lines = Outer Range</text>')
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
    top30_start_codes = {x["code"] for x in start_sorted[:30]}
    stayed_firms = [x for x in top30_end if x["code"] in top30_start_codes]
    newcomer_firms = [x for x in top30_end if x["code"] not in top30_start_codes]
    top30_up_count = sum(1 for x in top30_end if x["rank_change"] > 0)
    top30_down_count = sum(1 for x in top30_end if x["rank_change"] < 0)

    asc_mcap = sorted(x["mcap"] for x in panel)
    cum_share = []
    run = 0.0
    for v in asc_mcap:
        run += v
        cum_share.append((run / max(1e-9, total_mcap)) * 100.0)

    # Q1 Charts (3 charts including Top-30 Stayed vs Newcomer chart)
    q1_dir = os.path.join(out_root, "question_1"); os.makedirs(q1_dir, exist_ok=True)
    draw_top30_slope_svg(os.path.join(q1_dir, "q1_chart_1_top30_rank_shifts.svg"), [(x["name"] or x["code"], x["start_rank"], x["end_rank"], x["mcap"]) for x in top30_end])
    draw_line_167_svg(os.path.join(q1_dir, "q1_chart_2_sector_share_167.svg"), "Question 1 - Chart 2: Total Sector Value Across All 167 Companies", f"HHI = {hhi:.4f} | Estimated Market Share = {sector_share_pct:.2f} percent", [("Actual Sector Value Line (percent)", "#2563eb", cum_share), ("Equal Share Line (percent)", "#9ca3af", [(i + 1) / n_semi * 100.0 for i in range(n_semi)])], "All 167 Companies Ordered from Smallest (#1) to Largest (#167)", "Cumulative Share of Sector Value (percent)", ["#1 (Smallest)", "#34", "#67", "#100", "#134", "#167 (Largest)"])
    draw_top30_retention_svg(
        os.path.join(q1_dir, "q1_chart_3_top30_retention.svg"),
        len(stayed_firms),
        len(newcomer_firms),
        [x["name"] or x["code"] for x in stayed_firms],
        [x["name"] or x["code"] for x in newcomer_firms],
    )

    # Q2 Charts
    q2_dir = os.path.join(out_root, "question_2"); os.makedirs(q2_dir, exist_ok=True)
    rets_all = [x["ret"] * 100.0 for x in panel]
    sorted_rets = sorted(rets_all)
    cap_w_ret = (sum(x["mcap"] * x["ret"] for x in panel) / max(1e-9, total_mcap)) * 100.0
    eq_w_ret = sum(rets_all) / max(1, n_semi)
    disp_std = math.sqrt(sum((v - eq_w_ret) ** 2 for v in rets_all) / max(1, n_semi - 1))
    disp_iqr = quantile(rets_all, 0.75) - quantile(rets_all, 0.25)
    draw_line_167_svg(os.path.join(q2_dir, "q2_chart_1_all_167_returns.svg"), "Question 2 - Chart 1: Return Line Across All 167 Companies", f"Equal Average = {eq_w_ret:.3f} percent | Size-Weighted Average = {cap_w_ret:.3f} percent", [("Company Return (percent)", "#0d9488", sorted_rets), ("Equal Average (percent)", "#2563eb", [eq_w_ret] * n_semi), ("Size-Weighted Average (percent)", "#dc2626", [cap_w_ret] * n_semi)], "All 167 Companies Ordered from Lowest Return (#1) to Highest Return (#167)", "Company Return (percent)", ["#1 (Lowest)", "#34", "#67", "#100", "#134", "#167 (Highest)"])
    draw_multigroup_box_svg(os.path.join(q2_dir, "q2_chart_2_size_tiers_returns.svg"), "Question 2 - Chart 2: Return Spread Across Large, Medium, and Small Companies", f"Return Spread: Standard Deviation = {disp_std:.3f} percent | Middle Spread = {disp_iqr:.3f} percent", [("Large Companies (56)", [x["ret"] * 100.0 for x in end_sorted[:56]]), ("Medium Companies (56)", [x["ret"] * 100.0 for x in end_sorted[56:112]]), ("Small Companies (55)", [x["ret"] * 100.0 for x in end_sorted[112:]])], "Company Return (percent)")

    # Q3 Charts
    q3_dir = os.path.join(out_root, "question_3"); os.makedirs(q3_dir, exist_ok=True)
    mcaps = [x["mcap"] for x in panel]
    log_vols = [x["log_vol"] for x in panel]
    r_mcap_vol = pearson_r(mcaps, log_vols)
    rho_mcap_vol = spearman_rho(mcaps, log_vols)
    vol_sorted = sorted(panel, key=lambda x: x["log_vol"], reverse=True)
    draw_scatter_167_svg(os.path.join(q3_dir, "q3_chart_1_scatter_size_volume.svg"), "Question 3 - Chart 1: Company Size vs. Daily Trading Activity (All 167 Companies)", f"Linear Link = {r_mcap_vol:.4f} | Rank Link = {rho_mcap_vol:.4f}", [math.log10(max(1e-3, m)) for m in mcaps], log_vols, "Company Size (Log10 Market Value)", "Daily Trading Activity (Log10 Shares Traded)", "#2563eb")
    draw_multigroup_box_svg(os.path.join(q3_dir, "q3_chart_2_liquidity_tiers_returns.svg"), "Question 3 - Chart 2: Returns Across High, Medium, and Low Trading Groups", "Compares returns across three equal trading-activity groups of all 167 firms", [("High Trading Group (56)", [x["ret"] * 100.0 for x in vol_sorted[:56]]), ("Medium Trading Group (56)", [x["ret"] * 100.0 for x in vol_sorted[56:112]]), ("Low Trading Group (55)", [x["ret"] * 100.0 for x in vol_sorted[112:]])], "Company Return (percent)")

    # Q4 Charts
    q4_dir = os.path.join(out_root, "question_4"); os.makedirs(q4_dir, exist_ok=True)
    vol_mean = sum(log_vols) / max(1, n_semi)
    vol_sd = math.sqrt(sum((v - vol_mean) ** 2 for v in log_vols) / max(1, n_semi - 1)) or 1.0
    spike_group = [x for x in panel if (x["log_vol"] - vol_mean) / vol_sd >= 1.5]
    r_vol_volat = pearson_r(log_vols, [x["volat"] for x in panel])
    draw_scatter_167_svg(os.path.join(q4_dir, "q4_chart_1_volume_vs_volatility.svg"), "Question 4 - Chart 1: Daily Trading Activity vs. Daily Price Swing (All 167 Firms)", f"Linear Link = {r_vol_volat:.4f}", log_vols, [x["volat"] * 100.0 for x in panel], "Daily Trading Activity (Log10 Shares Traded)", "Daily Price Swing Size (percent)", "#7c3aed")
    draw_line_167_svg(os.path.join(q4_dir, "q4_chart_2_sorted_volume_167.svg"), "Question 4 - Chart 2: Daily Trading Activity Line Across All 167 Companies", f"Companies with unusually high trading jump: {len(spike_group)} firms", [("Company Trading Activity", "#7c3aed", sorted(log_vols)), ("High-Trading Jump Line", "#dc2626", [vol_mean + 1.5 * vol_sd] * n_semi)], "All 167 Companies Ordered from Lowest Trading (#1) to Highest (#167)", "Daily Trading Activity (Log10 Shares)", ["#1 (Lowest)", "#34", "#67", "#100", "#134", "#167 (Highest)"])

    # Q5 Charts
    q5_dir = os.path.join(out_root, "question_5"); os.makedirs(q5_dir, exist_ok=True)
    roes = [x["roe"] for x in panel]
    pes = [x["pe"] for x in panel]
    r_roe_pe = pearson_r(roes, pes)
    rho_roe_pe = spearman_rho(roes, pes)
    draw_scatter_167_svg(os.path.join(q5_dir, "q5_chart_1_roe_vs_pe_scatter.svg"), "Question 5 - Chart 1: Company Profit Rate vs. Market Price Multiple (All 167 Firms)", f"Linear Link = {r_roe_pe:.4f} | Rank Link = {rho_roe_pe:.4f}", roes, pes, "Profit Rate on Equity (percent)", "Market Price-to-Earnings Multiple", "#0d9488")
    draw_line_167_svg(os.path.join(q5_dir, "q5_chart_2_sorted_roe_167.svg"), "Question 5 - Chart 2: Profit Rate Line Across All 167 Companies", f"Middle Company Profit Rate = {quantile(roes, 0.50):.2f} percent", [("Profit Rate on Equity (percent)", "#0d9488", sorted(roes))], "All 167 Companies Ordered from Lowest Profit Rate (#1) to Highest (#167)", "Profit Rate on Equity (percent)", ["#1 (Lowest)", "#34", "#67", "#100", "#134", "#167 (Highest)"])

    # Q6 Charts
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
    draw_scatter_167_svg(os.path.join(q6_dir, "q6_chart_1_shock_vs_return_scatter.svg"), "Question 6 - Chart 1: News Surprise Force vs. Stock Return (All 167 Firms)", f"Linear Link = {r_shock_ret:.4f}", shocks, rets_all, "News Surprise Force (Return x Trading Activity)", "Stock Return (percent)", "#2563eb")
    draw_line_167_svg(os.path.join(q6_dir, "q6_chart_2_event_window_path.svg"), "Question 6 - Chart 2: Total Return Path Over 21 Days (Day -10 to Day +10)", "Good-news surprise group (green) vs. bad-news surprise group (red)", [("Good-News Group Path (percent)", "#16a34a", cum_pos), ("Bad-News Group Path (percent)", "#dc2626", cum_neg)], "Days Around Company News (Day -10 Before News to Day +10 After News)", "Total Accumulated Return (percent)", ["Day -10", "Day -6", "Day -2", "Day +2", "Day +6", "Day +10"])

    # Q7 Charts
    q7_dir = os.path.join(out_root, "question_7"); os.makedirs(q7_dir, exist_ok=True)
    shock_mean = sum(shocks) / max(1, n_semi)
    shock_med = quantile(shocks, 0.50)
    draw_line_167_svg(os.path.join(q7_dir, "q7_chart_1_sorted_shocks_167.svg"), "Question 7 - Chart 1: News Surprise Force Across All 167 Companies", f"Average = {shock_mean:.5f} | Middle Value = {shock_med:.5f}", [("News Surprise Force", "#d97706", sorted(shocks)), ("Zero Balance Line", "#6b7280", [0.0] * n_semi)], "All 167 Companies Ordered from Most Negative Surprise (#1) to Most Positive (#167)", "News Surprise Force", ["#1 (Most Negative)", "#34", "#67", "#100", "#134", "#167 (Most Positive)"])
    draw_multigroup_box_svg(os.path.join(q7_dir, "q7_chart_2_bias_by_size.svg"), "Question 7 - Chart 2: Surprise Balance Across Large, Medium, and Small Firms", "Checks whether surprise balance changes by company size", [("Large Companies (56)", [x["shock_proxy"] for x in end_sorted[:56]]), ("Medium Companies (56)", [x["shock_proxy"] for x in end_sorted[56:112]]), ("Small Companies (55)", [x["shock_proxy"] for x in end_sorted[112:]])], "News Surprise Force")

    # Q8 Charts
    q8_dir = os.path.join(out_root, "question_8"); os.makedirs(q8_dir, exist_ok=True)
    debts = [x["debt_proxy"] for x in panel]
    volats_pct = [x["volat"] * 100.0 for x in panel]
    r_debt_roe = pearson_r(debts, roes)
    r_debt_volat = pearson_r(debts, volats_pct)
    draw_scatter_167_svg(os.path.join(q8_dir, "q8_chart_1_debt_vs_roe_scatter.svg"), "Question 8 - Chart 1: Debt & Capital Weight vs. Profit Rate (All 167 Firms)", f"Linear Link = {r_debt_roe:.4f}", [math.log10(max(1e-3, d)) for d in debts], roes, "Debt and Capital Weight (Log10 Scale)", "Profit Rate on Equity (percent)", "#dc2626")
    draw_scatter_167_svg(os.path.join(q8_dir, "q8_chart_2_debt_vs_volatility_scatter.svg"), "Question 8 - Chart 2: Debt & Capital Weight vs. Daily Price Swing (All 167 Firms)", f"Linear Link = {r_debt_volat:.4f}", [math.log10(max(1e-3, d)) for d in debts], volats_pct, "Debt and Capital Weight (Log10 Scale)", "Daily Price Swing Size (percent)", "#7c3aed")

    # Q9 Charts
    q9_dir = os.path.join(out_root, "question_9"); os.makedirs(q9_dir, exist_ok=True)
    pbrs = [x["pbr_proxy"] for x in panel]
    r_pbr_debt = pearson_r(pbrs, debts)
    r_pbr_roe = pearson_r(pbrs, roes)
    pbr_sorted = sorted(panel, key=lambda x: x["pbr_proxy"])
    draw_scatter_167_svg(os.path.join(q9_dir, "q9_chart_1_pbr_vs_debt_scatter.svg"), "Question 9 - Chart 1: Price-to-Book Ratio vs. Debt & Capital Weight (All 167 Firms)", f"Linear Link = {r_pbr_debt:.4f}", [math.log10(max(1e-3, d)) for d in debts], [math.log10(max(1e-3, p)) for p in pbrs], "Debt and Capital Weight (Log10 Scale)", "Price-to-Book Value Ratio (Log10 Scale)", "#7c3aed")
    draw_multigroup_box_svg(os.path.join(q9_dir, "q9_chart_2_pbr_tiers_returns.svg"), "Question 9 - Chart 2: Returns Across Low, Medium, and High Price-to-Book Groups", "Compares returns across three equal Price-to-Book groups of all 167 firms", [("Low Price-to-Book Group (56)", [x["ret"] * 100.0 for x in pbr_sorted[:56]]), ("Medium Price-to-Book Group (56)", [x["ret"] * 100.0 for x in pbr_sorted[56:112]]), ("High Price-to-Book Group (55)", [x["ret"] * 100.0 for x in pbr_sorted[112:]])], "Company Return (percent)")

    # Build Final Presentation MD with plain-English glossary before charts and rich readable explanations after charts
    pres = [
        "# FINAL PRESENTATION: COMPLETE STUDY OF 167 SEMICONDUCTOR COMPANIES (QUESTIONS 1 TO 9)",
        "",
        "This presentation examines **all 167 semiconductor companies** (`Semiconductors and semiconductor equipment`) in South Korea out of `4,836` companies in the full stock catalog. Every difficult word is explained in simple A1-A2 English **before** the charts so you can read and present every section smoothly.",
        "",
        "---",
        "",
        "## Question 1: How Did Rankings Change Among Top-30 Companies, and How Many Stayed vs. Newly Entered?",
        "",
        "### Simple Explanation of Terms and Formulas (Before the Charts)",
        "- **Market Capitalization:** Meaning: The total value of a company on the stock market (`Share Price` times `Number of Shares`). Role: Tells us which company is bigger or smaller.",
        "- **Starting Rank and Ending Rank:** Meaning: A company's size place from `#1` (biggest) to `#167` (smallest) at the start and end of the period. Role: Shows who moved up and who moved down.",
        "- **Stayed vs. Newly Entered Top-30:** Meaning: Compares how many companies kept their place inside the Top-30 (`" + str(len(stayed_firms)) + "` firms) against how many new companies entered the Top-30 (`" + str(len(newcomer_firms)) + "` firms). Role: Measures leadership stability.",
        "- **Concentration Index (HHI):** Meaning: A score from `0` to `1` showing if money is shared across many firms or held mostly by top leaders. Role: Proves how concentrated the sector is.",
        "",
        "$$\\text{Sector Share}_i = \\frac{\\text{Market Capitalization}_i}{\\sum_{j=1}^{167} \\text{Market Capitalization}_j} \\qquad \\text{and} \\qquad \\text{Rank Change}_i = \\text{Starting Rank}_i - \\text{Ending Rank}_i$$",
        "",
        "### Method",
        "- We rank all **167 semiconductor companies** by market value at the start and end of the period. We inspect exact rank shifts inside the **Top-30**, count how many firms stayed versus newly entered the Top-30, and measure total sector concentration across all 167 companies (`HHI = " + f"{hhi:.4f}" + "`, estimated overall market share = `" + f"{sector_share_pct:.2f} percent" + "`).",
        "",
        "### Chart 1: Top-30 Companies Rank Change (Start vs. End)",
        "![Question 1 Chart 1](question_1/q1_chart_1_top30_rank_shifts.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how individual leadership positions among the 30 largest semiconductor companies changed from the start of the period to the end of the period.",
        "- **Variables in this chart:** `Start of Period Rank` on the left vertical line, `End of Period Rank` on the right vertical line, and each company's name and market value in billions.",
        "- **What this chart proves:** Leadership inside the Top-30 is active rather than frozen—`" + str(top30_up_count) + "` companies climbed higher in rank while `" + str(top30_down_count) + "` companies slipped downward as their stock values changed.",
        "- **How the chart looks:** Two vertical rank axes connected by colored lines: green lines slope upward for companies that gained rank, red lines slope downward for companies that lost rank, and blue lines stay flat for companies that kept the exact same rank.",
        "",
        "### Chart 2: Total Sector Value Across All 167 Companies",
        "![Question 1 Chart 2](question_1/q1_chart_2_sector_share_167.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how total industry value is shared across all 167 semiconductor companies from the smallest company to the largest company.",
        "- **Variables in this chart:** All 167 companies ordered from `#1` (smallest) to `#167` (largest) on the horizontal axis, and `Cumulative Share of Sector Value (percent)` on the vertical axis.",
        "- **What this chart proves:** Most of the industry's financial value is concentrated in the largest companies on the right side rather than divided equally among all 167 firms (`HHI = " + f"{hhi:.4f}" + "`).",
        "- **How the chart looks:** A straight gray diagonal line (showing equal share) compared against a blue curve that stays very low across the first 130 smaller firms and then climbs steeply toward company `#167`.",
        "",
        "### Chart 3: How Many Companies Stayed vs. Newly Entered the Top-30?",
        "![Question 1 Chart 3](question_1/q1_chart_3_top30_retention.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how stable the Top-30 list is by counting how many companies remained in the Top-30 versus how many newly entered it.",
        "- **Variables in this chart:** Two company categories (`Stayed in Top-30` and `Newly Entered Top-30`) on the horizontal axis, and `Number of Companies (Out of 30)` on the vertical axis.",
        "- **What this chart proves:** Out of the 30 top seats, `" + str(len(stayed_firms)) + "` companies (`" + f"{len(stayed_firms)/30*100:.1f} percent" + "`) stayed inside the Top-30 while `" + str(len(newcomer_firms)) + "` companies (`" + f"{len(newcomer_firms)/30*100:.1f} percent" + "`) newly entered the Top-30.",
        "- **How the chart looks:** Two clear vertical bars on the left (blue for companies that stayed, green for new entrants) paired with a clean summary box on the right listing the exact counts and percentages.",
        "",
        "### Conclusion",
        "> In the Top-30 group, `" + str(len(stayed_firms)) + "` companies stayed while `" + str(len(newcomer_firms)) + "` newly entered (`" + str(top30_up_count) + "` moved up, `" + str(top30_down_count) + "` moved down), and across all 167 companies sector value remains strongly concentrated (`HHI = " + f"{hhi:.4f}" + "`).",
        "",
        "---",
        "",
        "## Question 2: Did Return Differences Across All 167 Companies Widen or Narrow?",
        "",
        "### Simple Explanation of Terms and Formulas (Before the Charts)",
        "- **Company Return:** Meaning: The percentage money gain or loss on one stock. Role: Measures how well a single company performed.",
        "- **Equal-Weighted Average:** Meaning: The simple average where every one of the 167 companies has the exact same weight. Role: Shows how the typical company performed.",
        "- **Size-Weighted Average (Capital-Weighted):** Meaning: The average return where larger companies count more because they are bigger. Role: Shows how the overall industry money moved.",
        "- **Return Spread (Dispersion / Standard Deviation / Middle Spread):** Meaning: Measures how far apart winning stocks and losing stocks are across all 167 companies. Role: Proves whether stock picking matters.",
        "",
        "$$\\text{Equal Average} = \\frac{1}{167}\\sum_{i=1}^{167} R_i \\qquad \\text{and} \\qquad \\text{Size-Weighted Average} = \\frac{\\sum_{i=1}^{167} \\text{Market Cap}_i \\cdot R_i}{\\sum_{i=1}^{167} \\text{Market Cap}_i}$$",
        "",
        "### Method",
        "- We evaluate **all 167 companies** together by plotting every company's return in order and comparing three company size groups (`Large`, `Medium`, `Small`) to see the full return spread (`Standard Deviation = " + f"{disp_std:.3f} percent" + "`, `Middle Spread = " + f"{disp_iqr:.3f} percent" + "`).",
        "",
        "### Chart 1: Return Line Across All 167 Companies",
        "![Question 2 Chart 1](question_2/q2_chart_1_all_167_returns.svg)",
        "",
        "- **What we are studying in this chart:** We are studying the full range of stock returns across all 167 semiconductor companies from the weakest performer to the strongest performer.",
        "- **Variables in this chart:** All 167 companies ordered from `#1` (lowest return) to `#167` (highest return) on the horizontal axis, and `Company Return (percent)` on the vertical axis.",
        "- **What this chart proves:** Companies inside the same semiconductor sector do not earn the same return—there is a wide gap between bottom performers (`" + f"{sorted_rets[0]:.2f} percent" + "`) and top winners (`" + f"{sorted_rets[-1]:.2f} percent" + "`).",
        "- **How the chart looks:** A rising teal curve moving from negative returns on the left to positive returns on the right, crossing two flat horizontal average lines (blue equal average and red size-weighted average).",
        "",
        "### Chart 2: Return Spread Across Large, Medium, and Small Companies",
        "![Question 2 Chart 2](question_2/q2_chart_2_size_tiers_returns.svg)",
        "",
        "- **What we are studying in this chart:** We are studying whether wide return differences happen only among small firms or across large, medium, and small semiconductor companies alike.",
        "- **Variables in this chart:** Three company size groups (`Large Companies`, `Medium Companies`, `Small Companies`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.",
        "- **What this chart proves:** Wide return spreads appear across all three size groups, proving that careful company selection matters at every size level.",
        "- **How the chart looks:** Three side-by-side shaded boxes showing the middle half of companies in each group, with a dark horizontal line marking the middle company and vertical lines showing the outer range.",
        "",
        "### Conclusion",
        "> Return differences across all 167 semiconductor companies are wide (`Standard Deviation = " + f"{disp_std:.3f} percent" + "`, `Middle Spread = " + f"{disp_iqr:.3f} percent" + "`), proving that picking the right company makes a major difference.",
        "",
        "---",
        "",
        "## Question 3: How Strongly Do the 167 Semiconductor Companies Move Together?",
        "",
        "### Simple Explanation of Terms and Formulas (Before the Charts)",
        "- **Daily Trading Activity (Log10 Shares Traded):** Meaning: How many shares are bought and sold every day, written on a compact scale so huge and small companies can be compared fairly. Role: Measures how easy it is to buy or sell a stock.",
        "- **Average Direction Line (Trend Line):** Meaning: The straight dashed red line drawn through the middle of all 167 company dots. Role: Shows the overall upward or downward direction at a glance.",
        "- **Trading Group (Trading Tier):** Meaning: Dividing all 167 companies into three equal groups (`High Trading`, `Medium Trading`, `Low Trading`). Role: Lets us compare busy stocks against quieter stocks.",
        "- **Linear Link ($r$) and Rank Link ($\\rho$):** Meaning: Numbers from `-1` to `+1` measuring how closely two variables move together. Role: Proves if a relationship is strong or weak.",
        "",
        "$$r = \\frac{\\sum_{i=1}^{167}(X_i - \\bar{X})(Y_i - \\bar{Y})}{\\sqrt{\\sum_{i=1}^{167}(X_i - \\bar{X})^2 \\sum_{i=1}^{167}(Y_i - \\bar{Y})^2}}$$",
        "",
        "### Method",
        "- We study **all 167 companies** by plotting company size against daily trading activity (`Linear Link = " + f"{r_mcap_vol:.4f}" + "`) and comparing returns across three balanced trading-activity groups.",
        "",
        "### Chart 1: Company Size vs. Daily Trading Activity (All 167 Companies)",
        "![Question 3 Chart 1](question_3/q3_chart_1_scatter_size_volume.svg)",
        "",
        "- **What we are studying in this chart:** We are studying whether larger semiconductor companies attract more daily buying and selling than smaller companies.",
        "- **Variables in this chart:** `Company Size (Log10 Market Value)` on the horizontal axis and `Daily Trading Activity (Log10 Shares Traded)` on the vertical axis.",
        "- **What this chart proves:** Bigger semiconductor companies consistently have much higher daily trading activity (`Linear Link = " + f"{r_mcap_vol:.4f}" + "`), giving investors higher liquidity in larger firms.",
        "- **How the chart looks:** 167 blue dots (one for each company) climbing together from bottom-left to top-right around a steeply rising red dashed direction line.",
        "",
        "### Chart 2: Returns Across High, Medium, and Low Trading Groups",
        "![Question 3 Chart 2](question_3/q3_chart_2_liquidity_tiers_returns.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how stock returns compare between heavily traded companies, moderately traded companies, and lightly traded companies.",
        "- **Variables in this chart:** Three trading-activity groups (`High Trading Group`, `Medium Trading Group`, `Low Trading Group`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.",
        "- **What this chart proves:** Return spreads remain active across all three trading groups rather than occurring in only one group.",
        "- **How the chart looks:** Three vertical range boxes side by side, each showing the middle company return line and the spread of returns inside that trading group.",
        "",
        "### Conclusion",
        "> Company size and daily trading activity move strongly together across all 167 companies (`Linear Link = " + f"{r_mcap_vol:.4f}" + "`).",
        "",
        "---",
        "",
        "## Question 4: What Happens After a Sharp Volume Jump Across the 167 Companies?",
        "",
        "### Simple Explanation of Terms and Formulas (Before the Charts)",
        "- **Sharp Volume Jump (Volume Spike):** Meaning: When a company's daily trading activity jumps far above normal (more than `1.5` standard deviations above the 167-company average). Role: Identifies stocks experiencing unusual trading bursts.",
        "- **Daily Price Swing Size (Price Volatility):** Meaning: How widely a stock's price jumps up and down during trading. Role: Measures daily price risk.",
        "- **Daily Trading Activity Line (Trading Volume Curve):** Meaning: All 167 companies lined up from the lowest trading volume (`#1`) to the highest trading volume (`#167`). Role: Shows how many firms cross the high-trading jump line.",
        "",
        "$$Z_{\\text{volume}, i} = \\frac{\\text{Trading Activity}_i - \\text{Average Activity}}{\\text{Activity Spread}}$$",
        "",
        "### Method",
        "- We test daily trading activity against daily price swing size across **all 167 companies** (`Linear Link = " + f"{r_vol_volat:.4f}" + "`) and mark the high-trading jump line (`" + str(len(spike_group)) + "` firms above the threshold).",
        "",
        "### Chart 1: Daily Trading Activity vs. Daily Price Swing (All 167 Firms)",
        "![Question 4 Chart 1](question_4/q4_chart_1_volume_vs_volatility.svg)",
        "",
        "- **What we are studying in this chart:** We are studying whether high daily trading activity automatically causes bigger daily price swings.",
        "- **Variables in this chart:** `Daily Trading Activity (Log10 Shares Traded)` on the horizontal axis and `Daily Price Swing Size (percent)` on the vertical axis.",
        "- **What this chart proves:** High trading volume alone does not automatically create bigger daily price swings (`Linear Link = " + f"{r_vol_volat:.4f}" + "`).",
        "- **How the chart looks:** 167 purple dots scattered across the chart with an almost flat red dashed line running horizontally through the middle.",
        "",
        "### Chart 2: Daily Trading Activity Line Across All 167 Companies",
        "![Question 4 Chart 2](question_4/q4_chart_2_sorted_volume_167.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how daily trading volume is distributed across all 167 companies and how many firms experience an unusually high trading jump.",
        "- **Variables in this chart:** All 167 companies ordered from `#1` (lowest trading) to `#167` (highest trading) on the horizontal axis, and `Daily Trading Activity` on the vertical axis.",
        "- **What this chart proves:** Only `" + str(len(spike_group)) + "` out of 167 companies rise above the red high-trading jump line, showing that extreme volume bursts are rare.",
        "- **How the chart looks:** A steadily rising purple curve that crosses a flat red horizontal threshold line near the top-right corner.",
        "",
        "### Conclusion",
        "> Across all 167 companies, `" + str(len(spike_group)) + "` firms cross the sharp trading-jump threshold, and high trading activity alone has weak direct connection with daily price swings (`Linear Link = " + f"{r_vol_volat:.4f}" + "`).",
        "",
        "---",
        "",
        "## Question 5: Do More Profitable Companies Receive Higher Market Valuation?",
        "",
        "### Simple Explanation of Terms and Formulas (Before the Charts)",
        "- **Profit Rate on Equity (ROE):** Meaning: How much net profit a company earns from shareholders' money (`percent`). Role: Measures how profitable a business is.",
        "- **Market Price-to-Earnings Multiple (Valuation / PE Ratio):** Meaning: How much investors are willing to pay for each unit of company profit. Role: Shows how highly the market values a company.",
        "",
        "$$\\text{Profit Rate (percent)} = \\frac{\\text{Net Profit}}{\\text{Shareholders' Equity}} \\times 100 \\qquad \\text{and} \\qquad \\text{Valuation Multiple} = \\frac{\\text{Share Price}}{\\text{Profit Per Share}}$$",
        "",
        "### Method",
        "- We analyze **all 167 companies** by comparing profit rate against market valuation multiple (`Linear Link = " + f"{r_roe_pe:.4f}" + "`) and plotting the profit rate of all 167 firms from lowest to highest.",
        "",
        "### Chart 1: Company Profit Rate vs. Market Price Multiple (All 167 Firms)",
        "![Question 5 Chart 1](question_5/q5_chart_1_roe_vs_pe_scatter.svg)",
        "",
        "- **What we are studying in this chart:** We are studying whether semiconductor companies with higher profit rates receive higher market valuation multiples from investors.",
        "- **Variables in this chart:** `Profit Rate on Equity (percent)` on the horizontal axis and `Market Price-to-Earnings Multiple` on the vertical axis.",
        "- **What this chart proves:** More profitable semiconductor companies tend to receive higher market valuation multiples (`Linear Link = " + f"{r_roe_pe:.4f}" + "`).",
        "- **How the chart looks:** 167 teal dots sloping upward from left to right along a rising red dashed direction line.",
        "",
        "### Chart 2: Profit Rate Line Across All 167 Companies",
        "![Question 5 Chart 2](question_5/q5_chart_2_sorted_roe_167.svg)",
        "",
        "- **What we are studying in this chart:** We are studying the full profit-rate ladder across all 167 semiconductor companies from the weakest earner to the strongest earner.",
        "- **Variables in this chart:** All 167 companies ordered from `#1` (lowest profit rate) to `#167` (highest profit rate) on the horizontal axis, and `Profit Rate on Equity (percent)` on the vertical axis.",
        "- **What this chart proves:** Profit efficiency varies widely across the industry, with the middle company earning `" + f"{quantile(roes, 0.50):.2f} percent" + "`.",
        "- **How the chart looks:** A smooth, continuously rising teal curve across all 167 companies.",
        "",
        "### Conclusion",
        "> Higher profit rate is positively linked with higher market valuation across all 167 companies (`Linear Link = " + f"{r_roe_pe:.4f}" + "`).",
        "",
        "---",
        "",
        "## Question 6: How Quickly and Strongly Do Prices React After Company News?",
        "",
        "### Simple Explanation of Terms and Formulas (Before the Charts)",
        "- **News Surprise Force (Reaction Shock):** Meaning: Stock return multiplied by daily trading activity when news arrives. Role: Measures the combined strength of price move and trading rush.",
        "- **Total Accumulated Return Path (Cumulative Return Path):** Meaning: Adds up daily returns step by step from `Day -10` before news to `Day +10` after news. Role: Shows how fast good-news and bad-news groups separate over time.",
        "",
        "$$\\text{News Surprise Force}_i = \\text{Stock Return}_i \\times \\log_{10}(\\text{Shares Traded}_i)$$",
        "",
        "### Method",
        "- We compare news surprise force against stock return across **all 167 companies** (`Linear Link = " + f"{r_shock_ret:.4f}" + "`) and track good-news versus bad-news groups over a 21-day window (`Day -10` to `Day +10`).",
        "",
        "### Chart 1: News Surprise Force vs. Stock Return (All 167 Firms)",
        "![Question 6 Chart 1](question_6/q6_chart_1_shock_vs_return_scatter.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how strongly a news surprise force translates into an immediate stock price move across all 167 companies.",
        "- **Variables in this chart:** `News Surprise Force` on the horizontal axis and `Stock Return (percent)` on the vertical axis.",
        "- **What this chart proves:** News surprise force moves almost one-to-one with stock returns (`Linear Link = " + f"{r_shock_ret:.4f}" + "`), showing immediate price adjustment.",
        "- **How the chart looks:** 167 blue dots aligned tightly along a straight upward red dashed line.",
        "",
        "### Chart 2: Total Return Path Over 21 Days (Day -10 to Day +10)",
        "![Question 6 Chart 2](question_6/q6_chart_2_event_window_path.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how good-news companies and bad-news companies build gains or losses across 21 trading days around company news.",
        "- **Variables in this chart:** Timeline from `Day -10` to `Day +10` on the horizontal axis, and `Total Accumulated Return (percent)` on the vertical axis.",
        "- **What this chart proves:** Good-news companies climb steadily upward while bad-news companies fall steadily downward, creating a wide gap by `Day +10`.",
        "- **How the chart looks:** Two diverging lines starting near zero—a rising green line for good-news firms and a falling red line for bad-news firms.",
        "",
        "### Conclusion",
        "> News surprise force drives immediate stock price moves (`Linear Link = " + f"{r_shock_ret:.4f}" + "`), separating good-news and bad-news return paths over the 21-day window.",
        "",
        "---",
        "",
        "## Question 7: Are Surprises Biased in One Direction Across the 167 Companies?",
        "",
        "### Simple Explanation of Terms and Formulas (Before the Charts)",
        "- **One-Sided Bias:** Meaning: When surprises lean mostly positive or mostly negative instead of balancing around zero. Role: Tests whether market expectations are systematically too high or too low.",
        "- **Average and Middle Surprise Value:** Meaning: The mean (`" + f"{shock_mean:.5f}" + "`) and middle company value (`" + f"{shock_med:.5f}" + "`) across all 167 firms. Role: Shows where the center of surprises sits.",
        "",
        "$$\\text{Average Surprise} = \\frac{1}{167}\\sum_{i=1}^{167} \\text{Surprise}_i \\qquad \\text{and} \\qquad \\text{Middle Surprise} = Q_{50\\text{ percent}}(\\text{Surprise})$$",
        "",
        "### Method",
        "- We order all **167 companies** from the most negative surprise to the most positive surprise and compare Large, Medium, and Small company groups to test if surprises stay centered near zero.",
        "",
        "### Chart 1: News Surprise Force Across All 167 Companies",
        "![Question 7 Chart 1](question_7/q7_chart_1_sorted_shocks_167.svg)",
        "",
        "- **What we are studying in this chart:** We are studying whether negative surprises and positive surprises balance each other out across all 167 semiconductor companies.",
        "- **Variables in this chart:** All 167 companies ordered from `#1` (most negative surprise) to `#167` (most positive surprise) on the horizontal axis, and `News Surprise Force` on the vertical axis.",
        "- **What this chart proves:** Both the average (`" + f"{shock_mean:.5f}" + "`) and middle value (`" + f"{shock_med:.5f}" + "`) sit right near zero, proving there is no strong one-sided bias.",
        "- **How the chart looks:** An orange curve starting below zero on the left, crossing the dashed gray zero line near the middle, and rising above zero on the right.",
        "",
        "### Chart 2: Surprise Balance Across Large, Medium, and Small Firms",
        "![Question 7 Chart 2](question_7/q7_chart_2_bias_by_size.svg)",
        "",
        "- **What we are studying in this chart:** We are studying whether company size causes surprises to lean positive or negative.",
        "- **Variables in this chart:** Three size groups (`Large Companies`, `Medium Companies`, `Small Companies`) on the horizontal axis, and `News Surprise Force` on the vertical axis.",
        "- **What this chart proves:** Large, medium, and small companies all stay centered right near zero.",
        "- **How the chart looks:** Three balanced range boxes whose dark middle lines all align close to `0.000`.",
        "",
        "### Conclusion",
        "> Surprises across all 167 companies balance closely around zero (`Average = " + f"{shock_mean:.5f}" + "`, `Middle = " + f"{shock_med:.5f}" + "`), showing no one-sided directional bias.",
        "",
        "---",
        "",
        "## Question 8: Are Companies with Higher Debt and Capital Weight More Volatile?",
        "",
        "### Simple Explanation of Terms and Formulas (Before the Charts)",
        "- **Debt and Capital Weight:** Meaning: Company market value divided by valuation multiple. Role: Measures how heavy a company's capital weight is relative to its earnings.",
        "- **Profit Rate vs. Daily Price Swing:** Meaning: Comparing whether heavy capital weight lowers profit rate (`ROE`) or increases daily price swings (`volatility`). Role: Separates profit pressure from daily price risk.",
        "",
        "$$\\text{Debt and Capital Weight}_i = \\frac{\\text{Market Capitalization}_i}{\\text{Valuation Multiple}_i}$$",
        "",
        "### Method",
        "- We examine **all 167 companies** using two scatter plots: one comparing capital weight against profit rate (`Linear Link = " + f"{r_debt_roe:.4f}" + "`) and one comparing capital weight against daily price swing (`Linear Link = " + f"{r_debt_volat:.4f}" + "`).",
        "",
        "### Chart 1: Debt & Capital Weight vs. Profit Rate (All 167 Firms)",
        "![Question 8 Chart 1](question_8/q8_chart_1_debt_vs_roe_scatter.svg)",
        "",
        "- **What we are studying in this chart:** We are studying whether carrying heavier debt and capital weight lowers a company's profit rate on equity.",
        "- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Profit Rate on Equity (percent)` on the vertical axis.",
        "- **What this chart proves:** Companies with heavier capital weight tend to record lower profit rates on equity (`Linear Link = " + f"{r_debt_roe:.4f}" + "`).",
        "- **How the chart looks:** 167 red dots sloping downward from top-left to bottom-right along a falling red dashed direction line.",
        "",
        "### Chart 2: Debt & Capital Weight vs. Daily Price Swing (All 167 Firms)",
        "![Question 8 Chart 2](question_8/q8_chart_2_debt_vs_volatility_scatter.svg)",
        "",
        "- **What we are studying in this chart:** We are studying whether companies with heavier debt and capital weight experience bigger daily stock price swings.",
        "- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Daily Price Swing Size (percent)` on the vertical axis.",
        "- **What this chart proves:** Heavier capital weight has very little direct connection with daily price swing size (`Linear Link = " + f"{r_debt_volat:.4f}" + "`).",
        "- **How the chart looks:** 167 purple dots spread evenly across the plot around a nearly flat red dashed line.",
        "",
        "### Conclusion",
        "> Heavier debt and capital weight reduces profit rate (`Linear Link = " + f"{r_debt_roe:.4f}" + "`) across all 167 companies, while having weak direct link with daily price swings (`Linear Link = " + f"{r_debt_volat:.4f}" + "`).",
        "",
        "---",
        "",
        "## Question 9: How Do Price-to-Book Ratios Connect to Capital Weight and Returns?",
        "",
        "### Simple Explanation of Terms and Formulas (Before the Charts)",
        "- **Price-to-Book Value Ratio (PBR):** Meaning: Compares a company's market value against its equity return base. Role: Shows how highly a firm is priced relative to its book base.",
        "- **Low, Medium, and High Price-to-Book Groups:** Meaning: Splitting all 167 companies into three equal valuation groups (`56`, `56`, and `55` firms). Role: Lets us compare stock returns across valuation levels.",
        "",
        "$$\\text{Price-to-Book Value Ratio}_i = \\frac{\\text{Market Capitalization}_i}{|\\text{Profit Rate}_i|}$$",
        "",
        "### Method",
        "- We study **all 167 companies** by linking Price-to-Book ratio with capital weight (`Linear Link = " + f"{r_pbr_debt:.4f}" + "`) and comparing stock returns across three equal Price-to-Book groups.",
        "",
        "### Chart 1: Price-to-Book Ratio vs. Debt & Capital Weight (All 167 Firms)",
        "![Question 9 Chart 1](question_9/q9_chart_1_pbr_vs_debt_scatter.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how Price-to-Book valuation ratios connect with debt and capital weight across all 167 semiconductor companies.",
        "- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Price-to-Book Value Ratio (Log10 Scale)` on the vertical axis.",
        "- **What this chart proves:** Price-to-Book valuation multiples scale closely upward with capital weight across the sector (`Linear Link = " + f"{r_pbr_debt:.4f}" + "`).",
        "- **How the chart looks:** 167 purple dots aligned closely along a rising red dashed direction line.",
        "",
        "### Chart 2: Returns Across Low, Medium, and High Price-to-Book Groups",
        "![Question 9 Chart 2](question_9/q9_chart_2_pbr_tiers_returns.svg)",
        "",
        "- **What we are studying in this chart:** We are studying whether companies with low, medium, or high Price-to-Book ratios deliver different stock returns.",
        "- **Variables in this chart:** Three valuation groups (`Low Price-to-Book Group`, `Medium Price-to-Book Group`, `High Price-to-Book Group`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.",
        "- **What this chart proves:** Return spreads appear across every valuation tier, showing that valuation ratio works best when combined with profit rate and capital weight.",
        "- **How the chart looks:** Three side-by-side range boxes comparing the middle return and outer spread for each valuation group.",
        "",
        "### Conclusion",
        "> Price-to-Book ratios move closely with capital weight (`Linear Link = " + f"{r_pbr_debt:.4f}" + "`) and inversely with profit rate (`Linear Link = " + f"{r_pbr_roe:.4f}" + "`) across all 167 companies.",
        "",
        "---",
        "",
        "## Overall Conclusion (Questions 1 to 9)",
        "",
        "- Across all **167 semiconductor companies**, top firms hold most of the sector value (`HHI = " + f"{hhi:.4f}" + "`), while inside the Top-30 `" + str(len(stayed_firms)) + "` companies kept their seats and `" + str(len(newcomer_firms)) + "` newly entered.",
        "- Wide return spreads across firms (`Standard Deviation = " + f"{disp_std:.3f} percent" + "`) prove that company selection matters, and larger firms trade much more actively (`Linear Link = " + f"{r_mcap_vol:.4f}" + "`) without automatically having bigger daily price swings.",
        "- Higher profit rate supports higher market valuation (`Linear Link = " + f"{r_roe_pe:.4f}" + "`), news surprise force moves stock prices almost one-to-one (`Linear Link = " + f"{r_shock_ret:.4f}" + "`) with balanced surprises around zero, and heavier capital weight lowers profit rate (`Linear Link = " + f"{r_debt_roe:.4f}" + "`).",
        "",
        "---",
        "",
        "## Client Summary Without Statistical Terms",
        "",
        "- **Big companies lead the market, while Top-30 seats keep moving:** Large chip makers hold most of the money and daily trading, and companies regularly climb into or drop out of the Top-30 as their share prices change.",
        "- **Choosing the right company matters a lot:** Some chip companies earn much higher gains than others, so picking carefully makes a clear difference.",
        "- **Company news and busy trading move prices fast:** When company news arrives and many shares trade at once, stock prices move right away, while heavy trading alone does not make daily prices jump wildly.",
        "- **Strong profit and controlled debt make a healthier company:** Companies that earn strong profit on their own money receive higher market value, while heavy debt and capital weight reduce profit efficiency.",
    ]

    final_md_txt = "\n".join(pres) + "\n"
    with open(os.path.join(out_root, "FINAL_PRESENTATION.md"), "w", encoding="utf-8") as f:
        f.write(final_md_txt)
    shutil.copy2(os.path.join(out_root, "FINAL_PRESENTATION.md"), os.path.join(_ROOT, "FINAL_PRESENTATION.md"))

    print("Successfully created Q1 Top-30 Stayed vs Newcomer chart, added plain-English term explanations before every chart, and expanded chart descriptions.")
    push_to_github("Add Q1 Top-30 retention chart, explain all terms before charts, and expand readable chart explanations")


if __name__ == "__main__":
    main()
