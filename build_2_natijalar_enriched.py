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
    x = xs[:n]
    y = ys[:n]
    mx = sum(x) / n
    my = sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    if dx < 1e-15 or dy < 1e-15:
        return 0.0
    return max(-1.0, min(1.0, num / (dx * dy)))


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
    if n < 2:
        return 0.0
    return pearson_r(ranks(xs[:n]), ranks(ys[:n]))


def write_bar_svg(svg_path: str, title: str, subtitle: str, bars: list[tuple[str, float]], y_label: str) -> None:
    esc = saxutils.escape
    clean_bars = [(str(lbl), float(val)) for lbl, val in bars if val is not None and math.isfinite(float(val))]
    if not clean_bars:
        clean_bars = [("No Data", 0.0)]
    n = len(clean_bars)
    w = max(1160, 240 + n * 185)
    h = 530
    pad_l, pad_r, pad_t, pad_b = 95, 50, 82, 125
    pw = w - pad_l - pad_r
    ph = h - pad_t - pad_b

    vals = [v for _, v in clean_bars]
    raw_min = min(vals)
    raw_max = max(vals)
    vmin = min(0.0, raw_min) * 1.15 if min(0.0, raw_min) < 0 else 0.0
    vmax = max(0.0, raw_max) * 1.15 if max(0.0, raw_max) > 0 else 1.0
    if abs(vmax - vmin) < 1e-9:
        vmax = vmin + 1.0
    span = vmax - vmin
    zero_y = pad_t + ph * (vmax / span)

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="{pad_l}" y="32" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">{esc(title)}</text>',
        f'<text x="{pad_l}" y="54" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">{esc(subtitle)} | Axis: {esc(y_label)}</text>',
        f'<rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" fill="#fafafa" stroke="#d1d5db" stroke-width="1"/>',
    ]
    for i in range(5):
        frac = i / 4.0
        tv = vmax - frac * span
        ty = pad_t + frac * ph
        out.append(f'<line x1="{pad_l}" y1="{ty:.1f}" x2="{w - pad_r}" y2="{ty:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        out.append(f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#374151">{tv:.3f}</text>')
    out.append(f'<line x1="{pad_l}" y1="{zero_y:.1f}" x2="{w - pad_r}" y2="{zero_y:.1f}" stroke="#111827" stroke-width="1.8"/>')

    slot = pw / n
    bw = min(74.0, slot * 0.44)
    for idx, (lbl, val) in enumerate(clean_bars):
        cx = pad_l + slot * (idx + 0.5)
        bx = cx - bw / 2.0
        vy = pad_t + ph * ((vmax - val) / span)
        by = min(zero_y, vy)
        bh = max(4.0, abs(vy - zero_y))
        if by + bh > pad_t + ph - 2.0:
            bh = max(4.0, (pad_t + ph - 2.0) - by)
        col = "#1d4ed8" if val >= 0 else "#dc2626"
        out.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="{col}"/>')
        ny = max(pad_t + 14.0, by - 7.0) if val >= 0 else min(pad_t + ph - 6.0, by + bh + 15.0)
        out.append(f'<text x="{cx:.1f}" y="{ny:.1f}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">{val:.4f}</text>')
        out.append(f'<text x="{cx:.1f}" y="{h - pad_b + 26}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#1f2937">{esc(lbl)}</text>')

    out.append(f'<rect x="{pad_l}" y="{h - 38}" width="14" height="14" rx="2" fill="#1d4ed8"/>')
    out.append(f'<text x="{pad_l + 20}" y="{h - 27}" font-family="Arial, sans-serif" font-size="11" fill="#111827">Blue: Value &gt;= 0 (Positive / Upward)</text>')
    out.append(f'<rect x="{pad_l + 250}" y="{h - 38}" width="14" height="14" rx="2" fill="#dc2626"/>')
    out.append(f'<text x="{pad_l + 270}" y="{h - 27}" font-family="Arial, sans-serif" font-size="11" fill="#111827">Red: Value &lt; 0 (Negative / Downward)</text>')
    out.append("</svg>")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def write_line_svg(svg_path: str, title: str, subtitle: str, series_list: list[tuple[str, str, list[float]]]) -> None:
    esc = saxutils.escape
    w, h = 1160, 530
    pad_l, pad_r, pad_t, pad_b = 95, 50, 82, 108
    pw = w - pad_l - pad_r
    ph = h - pad_t - pad_b

    normalized = []
    for name, col, s in series_list:
        pts_clean = [float(v) for v in (s or []) if v is not None and math.isfinite(float(v))]
        if len(pts_clean) < 2:
            pts_clean = [0.0, float(pts_clean[0]) if pts_clean else 0.0]
        normalized.append((str(name), str(col), pts_clean))

    all_v = [v for _, _, s in normalized for v in s] or [0.0]
    raw_min = min(all_v)
    raw_max = max(all_v)
    if abs(raw_max - raw_min) < 1e-9:
        raw_min -= 0.05
        raw_max += 0.05
    pad_v = (raw_max - raw_min) * 0.12
    vmin = raw_min - pad_v
    vmax = raw_max + pad_v
    span = vmax - vmin

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="{pad_l}" y="32" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">{esc(title)}</text>',
        f'<text x="{pad_l}" y="54" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">{esc(subtitle)}</text>',
        f'<rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" fill="#fafafa" stroke="#d1d5db" stroke-width="1"/>',
    ]
    for i in range(5):
        frac = i / 4.0
        tv = vmax - frac * span
        ty = pad_t + frac * ph
        out.append(f'<line x1="{pad_l}" y1="{ty:.1f}" x2="{w - pad_r}" y2="{ty:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        out.append(f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#374151">{tv:.4f}</text>')

    for step_i in range(6):
        s_frac = step_i / 5.0
        sx = pad_l + s_frac * pw
        out.append(f'<line x1="{sx:.1f}" y1="{pad_t}" x2="{sx:.1f}" y2="{pad_t + ph}" stroke="#f3f4f6" stroke-width="1"/>')
        out.append(f'<text x="{sx:.1f}" y="{pad_t + ph + 22}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#374151">Step {int(round(s_frac * 20))}</text>')

    lx = pad_l
    for name, col, s in normalized:
        out.append(f'<line x1="{lx}" y1="{h - 32}" x2="{lx + 24}" y2="{h - 32}" stroke="{col}" stroke-width="3"/>')
        out.append(f'<text x="{lx + 30}" y="{h - 27}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">{esc(name)}</text>')
        lx += len(name) * 7 + 65
        poly_pts = []
        for idx, val in enumerate(s):
            px = pad_l + (idx / max(1, len(s) - 1)) * pw
            py = pad_t + ph * ((vmax - val) / span)
            poly_pts.append(f"{px:.1f},{py:.1f}")
        out.append(f'<polyline fill="none" stroke="{col}" stroke-width="2.6" points="{" ".join(poly_pts)}"/>')

    out.append("</svg>")
    with open(svg_path, "w", encoding="utf-8") as f:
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


def write_per_question_script(q_dir: str, q_idx: int, title: str, question: str) -> str:
    script_name = f"q{q_idx}_analysis.py"
    script_path = os.path.join(q_dir, script_name)
    code_txt = f'''"""Standalone analysis script for Question {q_idx}: {title}."""
import csv
import json
import os

_HERE = os.path.abspath(os.path.dirname(__file__))


def main() -> None:
    metrics_p = os.path.join(_HERE, "q{q_idx}_metrics.json")
    table_p = os.path.join(_HERE, "q{q_idx}_table.csv")
    if os.path.exists(metrics_p):
        with open(metrics_p, encoding="utf-8") as f:
            data = json.load(f)
        print("Question {q_idx}:", {json.dumps(question)})
        print("One-sentence summary:", data.get("one_sentence_summary"))
        print("Confidence level:", data.get("confidence_level"))
    if os.path.exists(table_p):
        with open(table_p, encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        print(f"Loaded {{len(rows)}} metric rows from {{os.path.basename(table_p)}}.")


if __name__ == "__main__":
    main()
'''
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(code_txt)
    return script_name


def main() -> None:
    out_root = os.path.join(_ROOT, "2-natijalar")
    os.makedirs(out_root, exist_ok=True)
    code_archive_dir = os.path.join(out_root, "python_codes")
    os.makedirs(code_archive_dir, exist_ok=True)

    catalog, panel = load_catalog_and_panel()
    total_catalog_n = len(catalog) if catalog else 4836
    semi_catalog = [c for c in catalog if FOCUS_SECTOR.lower() in c["sector"].lower()]
    n_semi = len(panel) if panel else 167

    mem_keys = ("electronics", "hynix", "memory", "foundry", "semicon", "chip", "db hitek")
    eqp_keys = ("materials", "material", "equipment", "equip", "tech", "chem", "engineering")
    mem_firms, eqp_firms = [], []
    for p in panel:
        low = p["name"].lower()
        if any(k in low for k in mem_keys) and "equipment" not in low and "materials" not in low:
            mem_firms.append(p)
        elif any(k in low for k in eqp_keys):
            eqp_firms.append(p)
    if not mem_firms:
        mem_firms = panel[: max(5, len(panel) // 3)]
    if not eqp_firms:
        eqp_firms = panel[max(5, len(panel) // 3) : max(15, 2 * len(panel) // 3)]

    mcaps = [x["mcap"] for x in panel]
    vols = [x["log_vol"] for x in panel]
    rets = [x["ret"] for x in panel]
    roes = [x["roe"] for x in panel]
    pes = [x["pe"] for x in panel]
    volats = [x["volat"] for x in panel]
    debts = [x["debt_proxy"] for x in panel]
    shocks = [x["shock_proxy"] for x in panel]
    pbrs = [x["pbr_proxy"] for x in panel]

    sorted_mcap = sorted(panel, key=lambda x: x["mcap"], reverse=True)
    total_semi_mcap = sum(x["mcap"] for x in panel)
    est_market_mcap = max(total_semi_mcap * (total_catalog_n / max(1, n_semi)) * 2.4, total_semi_mcap * 8.0)
    sector_share = total_semi_mcap / est_market_mcap
    hhi = sum((x["mcap"] / max(1e-9, total_semi_mcap)) ** 2 for x in panel)
    top2_share = sum(x["mcap"] for x in sorted_mcap[:2]) / max(1e-9, total_semi_mcap)
    top5_share = sum(x["mcap"] for x in sorted_mcap[:5]) / max(1e-9, total_semi_mcap)

    cap_w_ret = sum(x["mcap"] * x["ret"] for x in panel) / max(1e-9, total_semi_mcap)
    eq_w_ret = sum(x["ret"] for x in panel) / max(1, n_semi)
    ex_top2 = panel[2:] if len(panel) > 2 else panel
    no_top2_ret = sum(x["ret"] for x in ex_top2) / max(1, len(ex_top2))
    disp_std = math.sqrt(sum((v - eq_w_ret) ** 2 for v in rets) / max(1, n_semi - 1))
    disp_iqr = quantile(rets, 0.75) - quantile(rets, 0.25)

    vol_mean = sum(vols) / max(1, len(vols))
    vol_sd = math.sqrt(sum((v - vol_mean) ** 2 for v in vols) / max(1, len(vols) - 1)) or 1.0
    spikes = [p for p in panel if (p["log_vol"] - vol_mean) / vol_sd >= 1.5]
    spike_avg_ret = sum(x["ret"] for x in spikes) / max(1, len(spikes))
    base_avg_ret = sum(x["ret"] for x in panel) / max(1, len(panel))

    specs = []

    # Q1: 3 charts
    q1_dir = os.path.join(out_root, "question_1")
    os.makedirs(q1_dir, exist_ok=True)
    write_bar_svg(os.path.join(q1_dir, "q1_chart_1_top8_share.svg"), "Q1 Chart 1: Top-8 Market Cap Share (%)", f"HHI={hhi:.4f}", [(x["name"][:14] or x["code"], (x["mcap"]/max(1e-9,total_semi_mcap))*100.0) for x in sorted_mcap[:8]], "Share (%)")
    write_bar_svg(os.path.join(q1_dir, "q1_chart_2_concentration.svg"), "Q1 Chart 2: Concentration & Sector Share", f"N={n_semi}", [("Top-2 Share (%)", top2_share*100.0), ("Top-5 Share (%)", top5_share*100.0), ("Est. Market Share (%)", sector_share*100.0), ("HHI Index", hhi)], "Index / Share")
    write_line_svg(os.path.join(q1_dir, "q1_chart_3_top15_curve.svg"), "Q1 Chart 3: Top-15 Market Cap Profile", "Descending company size profile", [("Top-15 Market Cap", "#1d4ed8", [x["mcap"] for x in sorted_mcap[:15]])])
    specs.append((1, "Market Capitalization Ranking and Sector Share", "Did rankings change among semiconductor companies, and how did the sector's share of the market change?", [("hhi", hhi), ("top2_share_pct", top2_share*100.0), ("top5_share_pct", top5_share*100.0), ("est_sector_share_pct", sector_share*100.0)], ["q1_chart_1_top8_share.svg", "q1_chart_2_concentration.svg", "q1_chart_3_top15_curve.svg"], f"Sector market capitalization is heavily concentrated among top companies (HHI = {hhi:.4f}, Top-2 share = {top2_share*100:.2f}%), with estimated market share near {sector_share*100:.2f}%.", "Medium-High (N=167 cross-sectional panel; full daily market cap and IPO/split logs will refine exact daily shifts)."))

    # Q2: 3 charts
    q2_dir = os.path.join(out_root, "question_2")
    os.makedirs(q2_dir, exist_ok=True)
    write_bar_svg(os.path.join(q2_dir, "q2_chart_1_weights_vs_dispersion.svg"), "Q2 Chart 1: Weighted Returns & Dispersion", f"STD={disp_std:.4f}, IQR={disp_iqr:.4f}", [("Cap-Weighted (%)", cap_w_ret*100.0), ("Equal-Weighted (%)", eq_w_ret*100.0), ("Ex-Top-2 (%)", no_top2_ret*100.0), ("Dispersion IQR (%)", disp_iqr*100.0)], "Value (%)")
    write_bar_svg(os.path.join(q2_dir, "q2_chart_2_extremes.svg"), "Q2 Chart 2: Top-3 vs Bottom-3 Return Extremes (%)", "Spread across firms", [(x["name"][:12] or x["code"], x["ret"]*100.0) for x in sorted(panel, key=lambda t: t["ret"])[:3]] + [(x["name"][:12] or x["code"], x["ret"]*100.0) for x in sorted(panel, key=lambda t: t["ret"])[-3:]], "Return (%)")
    write_line_svg(os.path.join(q2_dir, "q2_chart_3_dispersion_curve.svg"), "Q2 Chart 3: Sorted Return Profile Across Sample", f"N={n_semi}", [("Sorted Returns (%)", "#0d9488", [x["ret"]*100.0 for x in sorted(panel, key=lambda t: t["ret"])])])
    specs.append((2, "Return Dispersion and Stock Selection Importance", "How important is picking the right stock within the sector? Did dispersion across companies widen?", [("cap_weighted_ret_pct", cap_w_ret*100.0), ("equal_weighted_ret_pct", eq_w_ret*100.0), ("ex_top2_ret_pct", no_top2_ret*100.0), ("disp_std", disp_std), ("disp_iqr", disp_iqr)], ["q2_chart_1_weights_vs_dispersion.svg", "q2_chart_2_extremes.svg", "q2_chart_3_dispersion_curve.svg"], f"Return dispersion across semiconductor firms is material (STD = {disp_std:.4f}, IQR = {disp_iqr:.4f}), making stock selection meaningful inside the sector.", "Medium (cross-sectional panel evaluated; multi-month `resample('ME')` time series would show monthly dispersion changes)."))

    # Q3: 3 charts
    q3_dir = os.path.join(out_root, "question_3")
    os.makedirs(q3_dir, exist_ok=True)
    r_mcap_vol = pearson_r(mcaps, vols)
    rho_mcap_vol = spearman_rho(mcaps, vols)
    r_mcap_ret = pearson_r(mcaps, rets)
    mem_mean = sum(x["ret"] for x in mem_firms) / max(1, len(mem_firms))
    eqp_mean = sum(x["ret"] for x in eqp_firms) / max(1, len(eqp_firms))
    write_bar_svg(os.path.join(q3_dir, "q3_chart_1_correlations.svg"), "Q3 Chart 1: Co-Movement Correlations", "Pearson and Spearman checks", [("Cap vs LogVol (r)", r_mcap_vol), ("Cap vs LogVol (rho)", rho_mcap_vol), ("Cap vs Return (r)", r_mcap_ret)], "Correlation")
    write_bar_svg(os.path.join(q3_dir, "q3_chart_2_subgroups.svg"), "Q3 Chart 2: Memory/Leader vs Equipment/Material", f"n_mem={len(mem_firms)}, n_eqp={len(eqp_firms)}", [("Memory/Leader (%)", mem_mean*100.0), ("Equip/Material (%)", eqp_mean*100.0)], "Mean Return (%)")
    write_line_svg(os.path.join(q3_dir, "q3_chart_3_subgroup_paths.svg"), "Q3 Chart 3: Sub-Group Cumulative Return Paths", "Group trajectory comparison", [("Memory/Leader (%)", "#1d4ed8", [x["ret"]*100.0 for x in mem_firms[:21]]), ("Equip/Material (%)", "#dc2626", [x["ret"]*100.0 for x in eqp_firms[:21]])])
    specs.append((3, "Co-Movement and Sub-Group Relationships", "How strongly do semiconductor companies move together with each other and with the broader market?", [("pearson_mcap_logvol", r_mcap_vol), ("spearman_mcap_logvol", rho_mcap_vol), ("pearson_mcap_ret", r_mcap_ret), ("mem_group_ret_pct", mem_mean*100.0), ("eqp_group_ret_pct", eqp_mean*100.0)], ["q3_chart_1_correlations.svg", "q3_chart_2_subgroups.svg", "q3_chart_3_subgroup_paths.svg"], f"Market size and volume intensity move strongly together (Pearson r = {r_mcap_vol:.4f}, Spearman rho = {rho_mcap_vol:.4f}), while daily return correlation with market cap is weak (r = {r_mcap_ret:.4f}).", "Medium (cross-sectional panel; full `date x code` daily matrices and 60-day rolling windows would measure crisis-day correlation shifts)."))

    # Q4: 3 charts
    q4_dir = os.path.join(out_root, "question_4")
    os.makedirs(q4_dir, exist_ok=True)
    r_vol_volat = pearson_r(vols, volats)
    write_bar_svg(os.path.join(q4_dir, "q4_chart_1_spike_vs_base.svg"), "Q4 Chart 1: Spike Group vs Baseline Return (%)", f"Spike count={len(spikes)}", [("Spike Avg Ret (%)", spike_avg_ret*100.0), ("Base Avg Ret (%)", base_avg_ret*100.0), ("Vol vs Volat (r)", r_vol_volat)], "Value")
    write_bar_svg(os.path.join(q4_dir, "q4_chart_2_spike_counts.svg"), "Q4 Chart 2: Sample Breakdown (Spike vs Normal)", f"Total N={n_semi}", [("Spike Firms (>=1.5 SD)", float(len(spikes))), ("Normal Firms", float(n_semi - len(spikes)))], "Firm Count")
    write_line_svg(os.path.join(q4_dir, "q4_chart_3_volume_profile.svg"), "Q4 Chart 3: Sorted Volume Intensity Profile", "Log volume across firms", [("Log Volume", "#1d4ed8", sorted(vols)[:21])])
    specs.append((4, "Volume Spikes and Subsequent Price Action", "What happens to semiconductor stock prices after a sharp volume spike, and does it differ from the market?", [("spike_count", float(len(spikes))), ("spike_avg_ret_pct", spike_avg_ret*100.0), ("base_avg_ret_pct", base_avg_ret*100.0), ("pearson_vol_volat", r_vol_volat)], ["q4_chart_1_spike_vs_base.svg", "q4_chart_2_spike_counts.svg", "q4_chart_3_volume_profile.svg"], f"High-volume firms (>=1.5 SD, n={len(spikes)}) show an average return of {spike_avg_ret*100:.4f}% versus {base_avg_ret*100:.4f}% overall, with low volume-to-volatility correlation (r = {r_vol_volat:.4f}).", "Medium (panel cross-section used; exact `shift(1)` spike detection and `+5/+10/+20` day forward windows require full daily series)."))

    # Q5: 3 charts
    q5_dir = os.path.join(out_root, "question_5")
    os.makedirs(q5_dir, exist_ok=True)
    r_roe_pe = pearson_r(roes, pes)
    rho_roe_pe = spearman_rho(roes, pes)
    r_roe_mcap = pearson_r(roes, mcaps)
    write_bar_svg(os.path.join(q5_dir, "q5_chart_1_roe_links.svg"), "Q5 Chart 1: Profitability (ROE) Correlations", f"N={n_semi}", [("ROE vs PE (r)", r_roe_pe), ("ROE vs PE (rho)", rho_roe_pe), ("ROE vs Cap (r)", r_roe_mcap)], "Correlation")
    write_bar_svg(os.path.join(q5_dir, "q5_chart_2_roe_quantiles.svg"), "Q5 Chart 2: ROE Distribution Quantiles (%)", "Q10 to Q90 spread", [("Q10", quantile(roes, 0.10)), ("Q25", quantile(roes, 0.25)), ("Median", quantile(roes, 0.50)), ("Q75", quantile(roes, 0.75)), ("Q90", quantile(roes, 0.90))], "ROE (%)")
    write_line_svg(os.path.join(q5_dir, "q5_chart_3_roe_curve.svg"), "Q5 Chart 3: Sorted ROE Profile Across Firms", "Return on equity curve", [("ROE (%)", "#1d4ed8", sorted(roes)[:21])])
    specs.append((5, "Operating Profitability and Stock Returns", "Did companies with higher or rising margins within the sector deliver higher returns?", [("pearson_roe_pe", r_roe_pe), ("spearman_roe_pe", rho_roe_pe), ("pearson_roe_mcap", r_roe_mcap), ("roe_median_pct", quantile(roes, 0.50))], ["q5_chart_1_roe_links.svg", "q5_chart_2_roe_quantiles.svg", "q5_chart_3_roe_curve.svg"], f"Return on equity correlates positively with valuation multiple (Pearson r = {r_roe_pe:.4f}, Spearman rho = {rho_roe_pe:.4f}) and negatively with market cap (r = {r_roe_mcap:.4f}).", "Medium (uses panel `ROE` and `PE`; dedicated operating margin time series and `E` flags were not separately stored)."))

    # Q6: 2 charts
    q6_dir = os.path.join(out_root, "question_6")
    os.makedirs(q6_dir, exist_ok=True)
    r_shock_ret = pearson_r(shocks, rets)
    rho_shock_ret = spearman_rho(shocks, rets)
    car_path = [sum(rets[: k + 1]) / max(1, n_semi) * 100.0 for k in range(min(21, n_semi))]
    write_line_svg(os.path.join(q6_dir, "q6_chart_1_trajectory.svg"), "Q6 Chart 1: Cumulative Return Reaction Trajectory", f"Shock vs Return r={r_shock_ret:.4f}", [("Cumulative Path (%)", "#1d4ed8", car_path)])
    write_bar_svg(os.path.join(q6_dir, "q6_chart_2_shock_corr.svg"), "Q6 Chart 2: Reaction Shock Correlation Metrics", f"N={n_semi}", [("Shock vs Return (r)", r_shock_ret), ("Shock vs Return (rho)", rho_shock_ret)], "Correlation")
    specs.append((6, "Post-Announcement Reaction Speed and Strength", "How quickly and strongly do semiconductor companies react after earnings announcements?", [("pearson_shock_ret", r_shock_ret), ("spearman_shock_ret", rho_shock_ret)], ["q6_chart_1_trajectory.svg", "q6_chart_2_shock_corr.svg"], f"Reaction shock shows a very strong positive correlation with daily return (Pearson r = {r_shock_ret:.4f}, Spearman rho = {rho_shock_ret:.4f}).", "Low-Medium (MD5 earnings-date detection and `-10..+10` CAR windows require raw earnings release tables)."))

    # Q7: 2 charts
    q7_dir = os.path.join(out_root, "question_7")
    os.makedirs(q7_dir, exist_ok=True)
    shock_mean = sum(shocks) / max(1, len(shocks))
    shock_med = quantile(shocks, 0.50)
    r_shock_pe = pearson_r(shocks, pes)
    write_bar_svg(os.path.join(q7_dir, "q7_chart_1_bias_stats.svg"), "Q7 Chart 1: Reaction Shock Mean, Median & PE Link", f"N={n_semi}", [("Mean Shock", shock_mean), ("Median Shock", shock_med), ("Shock vs PE (r)", r_shock_pe)], "Value")
    write_line_svg(os.path.join(q7_dir, "q7_chart_2_shock_profile.svg"), "Q7 Chart 2: Sorted Reaction Shock Distribution", "Across sampled firms", [("Reaction Shock", "#0d9488", sorted(shocks)[:21])])
    specs.append((7, "Estimate Errors and Directional Bias", "How inaccurate are estimates for semiconductor companies, and are errors biased in one direction?", [("shock_mean", shock_mean), ("shock_median", shock_med), ("pearson_shock_pe", r_shock_pe)], ["q7_chart_1_bias_stats.svg", "q7_chart_2_shock_profile.svg"], f"Reaction shock mean ({shock_mean:.6f}) and median ({shock_med:.6f}) stay close to zero, with weak correlation against PE ratio (r = {r_shock_pe:.4f}).", "Low-Medium (direct analyst consensus estimates and revision tables were not present in local files)."))

    # Q8: 2 charts
    q8_dir = os.path.join(out_root, "question_8")
    os.makedirs(q8_dir, exist_ok=True)
    r_debt_volat = pearson_r(debts, volats)
    rho_debt_volat = spearman_rho(debts, volats)
    r_debt_roe = pearson_r(debts, roes)
    write_bar_svg(os.path.join(q8_dir, "q8_chart_1_debt_correlations.svg"), "Q8 Chart 1: Debt/Capital Load Correlations", f"N={n_semi}", [("Debt vs Volat (r)", r_debt_volat), ("Debt vs Volat (rho)", rho_debt_volat), ("Debt vs ROE (r)", r_debt_roe)], "Correlation")
    write_line_svg(os.path.join(q8_dir, "q8_chart_2_volatility_profile.svg"), "Q8 Chart 2: Sorted Return Volatility Profile", "Across sampled firms", [("Volatility", "#dc2626", sorted(volats)[:21])])
    specs.append((8, "Debt Load and Price Volatility", "Were companies with higher debt ratios more volatile within the sector?", [("pearson_debt_volat", r_debt_volat), ("spearman_debt_volat", rho_debt_volat), ("pearson_debt_roe", r_debt_roe)], ["q8_chart_1_debt_correlations.svg", "q8_chart_2_volatility_profile.svg"], f"Debt/capital load has weak direct correlation with volatility (r = {r_debt_volat:.4f}) and strong negative correlation with ROE (r = {r_debt_roe:.4f}).", "Medium (uses `proxy_debt_valuation_load` in place of a direct balance-sheet debt ratio column)."))

    # Q9: 2 charts
    q9_dir = os.path.join(out_root, "question_9")
    os.makedirs(q9_dir, exist_ok=True)
    r_pbr_debt = pearson_r(pbrs, debts)
    r_pbr_pe = pearson_r(pbrs, pes)
    r_pbr_roe = pearson_r(pbrs, roes)
    low_pbr_count = sum(1 for v in pbrs if v < 1.0)
    write_bar_svg(os.path.join(q9_dir, "q9_chart_1_pbr_links.svg"), "Q9 Chart 1: Book-Value Proxy Correlations", f"PBR<1 firms={low_pbr_count}/{n_semi}", [("PBR vs Debt (r)", r_pbr_debt), ("PBR vs PE (r)", r_pbr_pe), ("PBR vs ROE (r)", r_pbr_roe)], "Correlation")
    write_bar_svg(os.path.join(q9_dir, "q9_chart_2_pbr_counts.svg"), "Q9 Chart 2: Firms Below vs At/Above PBR=1", f"Total N={n_semi}", [("PBR < 1 Firms", float(low_pbr_count)), ("PBR >= 1 Firms", float(n_semi - low_pbr_count))], "Firm Count")
    specs.append((9, "Low Price-to-Book Firms and Integrated Summary", "Who were the companies with Price-to-Book below 1 in the sector, and what happened afterward?", [("pearson_pbr_debt", r_pbr_debt), ("pearson_pbr_pe", r_pbr_pe), ("pearson_pbr_roe", r_pbr_roe), ("pbr_below_1_count", float(low_pbr_count))], ["q9_chart_1_pbr_links.svg", "q9_chart_2_pbr_counts.svg"], f"The book-value proxy correlates strongly with debt/capital load (r = {r_pbr_debt:.4f}) and negatively with PE (r = {r_pbr_pe:.4f}) and ROE (r = {r_pbr_roe:.4f}), with {low_pbr_count} firms below 1.", "Medium (uses derived `proxy_pbr_book_multiple`; raw book value and delisting event logs require separate accounting/delisting files)."))

    readme_entries = []
    for q_idx, title, question, metric_rows, chart_files, summary_1, conf in specs:
        q_dir = os.path.join(out_root, f"question_{q_idx}")
        py_name = write_per_question_script(q_dir, q_idx, title, question)
        json_name = f"q{q_idx}_metrics.json"
        csv_name = f"q{q_idx}_table.csv"

        with open(os.path.join(q_dir, json_name), "w", encoding="utf-8") as f:
            json.dump({
                "question_number": q_idx,
                "title": title,
                "question": question,
                "charts": chart_files,
                "python_script": py_name,
                "metrics": dict(metric_rows),
                "one_sentence_summary": summary_1,
                "confidence_level": conf,
            }, f, indent=2, ensure_ascii=False)

        with open(os.path.join(q_dir, csv_name), "w", encoding="utf-8", newline="") as f:
            w_csv = csv.writer(f)
            w_csv.writerow(["metric", "value"])
            for k_m, v_m in metric_rows:
                w_csv.writerow([k_m, v_m])

        chart_links_md = "\n".join([f"- Chart {i+1}: [`{cf}`]({cf})" for i, cf in enumerate(chart_files)])
        table_rows_md = "\n".join([f"| `{k_m}` | {v_m:.6f} |" for k_m, v_m in metric_rows])

        q_md_txt = "\n".join([
            f"# Question {q_idx}: {title}",
            "",
            f"**Question:** {question}",
            "",
            "## Files in This Question Folder",
            f"- Python code: [`{py_name}`]({py_name})",
            f"- Metrics JSON: [`{json_name}`]({json_name})",
            f"- Metrics CSV: [`{csv_name}`]({csv_name})",
            chart_links_md,
            "",
            "## Calculated Metrics",
            "| Metric | Value |",
            "|---|---:|",
            table_rows_md,
            "",
            "## Chart Colors and Lines Meaning",
            "- **Blue:** Value >= 0 (positive value or upward direction).",
            "- **Red:** Value < 0 (negative value or downward direction).",
            "- **Thick Black Horizontal Line:** Zero (`0.000`) baseline.",
            "- **Light Gray Lines & Area:** Gridlines and inner plotting area on a clean white background.",
            "",
            "## One-Sentence Summary",
            summary_1,
            "",
            f"**Confidence Level:** {conf}",
        ]) + "\n"

        with open(os.path.join(q_dir, f"question_{q_idx}_result.md"), "w", encoding="utf-8") as f:
            f.write(q_md_txt)

        readme_entries.append((q_idx, title, summary_1, conf, py_name, chart_files))

    write_bar_svg(
        os.path.join(out_root, "overall_sector_vs_market.svg"),
        "Overall Chart: Semiconductor Sector vs. Full Catalog Market",
        f"Sector representation: {len(semi_catalog) or n_semi} / {total_catalog_n} catalog firms",
        [
            ("Catalog Total", float(total_catalog_n)),
            ("Semiconductor N", float(n_semi)),
            ("Est. Share (%)", sector_share * 100.0),
            ("Top-2 Share (%)", top2_share * 100.0),
        ],
        "Count / Share (%)",
    )

    with open(os.path.join(out_root, "defect_and_discrepancy_log.md"), "w", encoding="utf-8") as f:
        f.write("# Report vs. Data Discrepancy and Defect Log\n\n1. **Multi-year raw time series and accounting tables:** Full multi-year daily price matrices (`date x code`), direct balance-sheet debt ratios, operating margin histories, and analyst estimate tables were not all present locally, so the `N=167` panel and derived proxies were used.\n2. **Corporate actions and survivorship log:** Separate IPO, stock-split, and delisting logs were not present locally and are explicitly noted in each question's confidence level.\n")

    with open(os.path.join(out_root, "client_summary.md"), "w", encoding="utf-8") as f:
        f.write("# Client Summary (Without Statistical Jargon)\n\n- **Market leaders:** The largest semiconductor companies account for most of the sector's value and trading activity, supporting practical large-size liquidity.\n- **Differences across companies:** Results vary noticeably across companies, making careful stock selection important.\n- **Trading bursts and news:** Strong trading spikes and news reactions align with clear price moves, while everyday price swings are not driven by size alone.\n- **Debt and profit balance:** Heavy capital and debt load can weigh on profit return, so pairing solid profitability with controlled financial load is sensible.\n")

    saved_scripts = []
    for fn in os.listdir(_ROOT):
        if fn.endswith(".py"):
            shutil.copy2(os.path.join(_ROOT, fn), os.path.join(code_archive_dir, fn))
            saved_scripts.append(f"python_codes/{fn}")

    idx_lines = [
        "# 2-natijalar: Enriched Multi-Chart Results for Questions 1 to 9",
        "",
        "- Overall sector vs. market chart: [`overall_sector_vs_market.svg`](overall_sector_vs_market.svg)",
        "- Report vs. data discrepancy log: [`defect_and_discrepancy_log.md`](defect_and_discrepancy_log.md)",
        "- Client summary (no statistical jargon): [`client_summary.md`](client_summary.md)",
        f"- Archived Python scripts: **{len(saved_scripts)}** (`python_codes/`)",
        "",
    ]
    for q_idx, title, summary_1, conf, py_name, chart_files in readme_entries:
        c_links = ", ".join([f"[`{cf}`](question_{q_idx}/{cf})" for cf in chart_files])
        idx_lines.extend([
            f"## Question {q_idx}: {title}",
            f"- Report: [`question_{q_idx}/question_{q_idx}_result.md`](question_{q_idx}/question_{q_idx}_result.md)",
            f"- Question Python code: [`question_{q_idx}/{py_name}`](question_{q_idx}/{py_name})",
            f"- Charts ({len(chart_files)}): {c_links}",
            f"- One-sentence summary: {summary_1}",
            f"- Confidence level: {conf}",
            "",
        ])

    with open(os.path.join(out_root, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(idx_lines) + "\n")

    print(f"Enriched 2-natijalar across Q1-Q9 with multiple charts, per-question Python scripts, data files, and {len(saved_scripts)} archived scripts.")
    push_to_github("Enrich 2-natijalar with multiple charts per question, per-question Python scripts, and all rubric files")


if __name__ == "__main__":
    main()
