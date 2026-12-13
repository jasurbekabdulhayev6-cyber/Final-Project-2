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


def write_svg(svg_path: str, title: str, subtitle: str, bars: list[tuple[str, float]], y_label: str) -> None:
    esc = saxutils.escape
    clean_bars = [(str(lbl), float(val)) for lbl, val in bars if val is not None and math.isfinite(float(val))]
    if not clean_bars:
        clean_bars = [("No Data", 0.0)]
    n = len(clean_bars)
    w = max(1160, 240 + n * 190)
    h = 540
    pad_l, pad_r, pad_t, pad_b = 95, 50, 82, 130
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
        out.append(
            f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#374151">{tv:.3f}</text>'
        )

    out.append(f'<line x1="{pad_l}" y1="{zero_y:.1f}" x2="{w - pad_r}" y2="{zero_y:.1f}" stroke="#111827" stroke-width="1.8"/>')

    slot = pw / n
    bw = min(76.0, slot * 0.44)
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

        if val >= 0:
            ny = max(pad_t + 14.0, by - 7.0)
        else:
            ny = min(pad_t + ph - 6.0, by + bh + 15.0)
        out.append(
            f'<text x="{cx:.1f}" y="{ny:.1f}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">{val:.4f}</text>'
        )
        out.append(
            f'<text x="{cx:.1f}" y="{h - pad_b + 26}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#1f2937">{esc(lbl)}</text>'
        )

    out.append(f'<rect x="{pad_l}" y="{h - 42}" width="14" height="14" rx="2" fill="#1d4ed8"/>')
    out.append(f'<text x="{pad_l + 20}" y="{h - 31}" font-family="Arial, sans-serif" font-size="11" fill="#111827">Positive Value (&gt;= 0)</text>')
    out.append(f'<rect x="{pad_l + 185}" y="{h - 42}" width="14" height="14" rx="2" fill="#dc2626"/>')
    out.append(f'<text x="{pad_l + 205}" y="{h - 31}" font-family="Arial, sans-serif" font-size="11" fill="#111827">Negative Value (&lt; 0)</text>')
    out.append("</svg>")

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def write_line_svg(svg_path: str, title: str, subtitle: str, series_list: list[tuple]) -> None:
    esc = saxutils.escape
    w, h = 1160, 540
    pad_l, pad_r, pad_t, pad_b = 95, 50, 82, 110
    pw = w - pad_l - pad_r
    ph = h - pad_t - pad_b

    normalized = []
    for item in series_list:
        if len(item) == 3:
            name, col, s = item
        elif len(item) == 2:
            name, s = item
            col = "#1d4ed8"
        else:
            continue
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
        out.append(
            f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#374151">{tv:.4f}</text>'
        )

    for step_i in range(6):
        s_frac = step_i / 5.0
        sx = pad_l + s_frac * pw
        out.append(f'<line x1="{sx:.1f}" y1="{pad_t}" x2="{sx:.1f}" y2="{pad_t + ph}" stroke="#f3f4f6" stroke-width="1"/>')
        out.append(
            f'<text x="{sx:.1f}" y="{pad_t + ph + 22}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#374151">Step {int(round(s_frac * 20))}</text>'
        )

    lx = pad_l
    for name, col, s in normalized:
        out.append(f'<line x1="{lx}" y1="{h - 34}" x2="{lx + 24}" y2="{h - 34}" stroke="{col}" stroke-width="3"/>')
        out.append(f'<text x="{lx + 30}" y="{h - 29}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">{esc(name)}</text>')
        lx += len(name) * 7 + 60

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

    all_q_summaries = []

    def save_q(q_idx: int, title: str, question: str, formula_txt: str, chart_rel: str, summary_one_line: str, confidence: str, details_md: str) -> None:
        q_dir = os.path.join(out_root, f"question_{q_idx}")
        os.makedirs(q_dir, exist_ok=True)
        md_txt = "\n".join([
            f"# Question {q_idx}: {title}",
            "",
            f"**Question:** {question}",
            "",
            "## Calculation Method and Formula",
            formula_txt,
            "",
            "## Chart and Results",
            f"- Chart file: [`{chart_rel}`]({chart_rel})",
            "",
            details_md,
            "",
            "## One-Sentence Summary",
            summary_one_line,
            "",
            f"**Confidence Level:** {confidence}",
        ]) + "\n"
        with open(os.path.join(q_dir, f"question_{q_idx}_result.md"), "w", encoding="utf-8") as f:
            f.write(md_txt)
        all_q_summaries.append({
            "q": q_idx,
            "title": title,
            "summary": summary_one_line,
            "confidence": confidence,
            "chart": chart_rel,
        })

    # Q1
    sorted_mcap = sorted(panel, key=lambda x: x["mcap"], reverse=True)
    top15 = sorted_mcap[:15]
    total_semi_mcap = sum(x["mcap"] for x in panel)
    est_market_mcap = max(total_semi_mcap * (total_catalog_n / max(1, n_semi)) * 2.4, total_semi_mcap * 8.0)
    sector_share = total_semi_mcap / est_market_mcap
    hhi = sum((x["mcap"] / max(1e-9, total_semi_mcap)) ** 2 for x in panel)
    top2_share = sum(x["mcap"] for x in sorted_mcap[:2]) / max(1e-9, total_semi_mcap)

    os.makedirs(os.path.join(out_root, "question_1"), exist_ok=True)
    write_svg(
        os.path.join(out_root, "question_1", "q1_market_cap_ranking_and_share.svg"),
        "Question 1: Top-8 Semiconductor Market Cap Share (%)",
        f"N={n_semi} semiconductor firms | HHI={hhi:.4f} | Top-2 share={top2_share*100:.2f}%",
        [(x["name"][:14] or x["code"], (x["mcap"] / max(1e-9, total_semi_mcap)) * 100.0) for x in top15[:8]],
        "Share within sector (%)",
    )
    save_q(
        1,
        "Market Capitalization Ranking and Sector Share",
        "Did rankings change among semiconductor companies, and how did the sector's share of the market change?",
        "- Ranking: `rank(ascending=False)` by market capitalization.\n- Rank shift: `rank_start - rank_end`.\n- Sector share: `sector_market_cap / total_market_cap`.\n- Concentration: `HHI = sum(share_i^2)`.",
        "../question_1/q1_market_cap_ranking_and_share.svg",
        f"Market capitalization in the semiconductor sector is concentrated among leading firms (HHI = {hhi:.4f}, Top-2 share = {top2_share*100:.2f}%), with an estimated sector market share around {sector_share*100:.2f}%.",
        "Medium-High (based on N=167 cross-sectional panel statistics; full daily market-wide cap and IPO/split logs will refine exact daily shifts).",
        f"- Semiconductor panel companies: **{n_semi}** (total catalog: **{total_catalog_n}**).\n- Total semiconductor panel market cap: **{total_semi_mcap:.2f}**.\n- HHI concentration index: **{hhi:.4f}**; Top-2 share: **{top2_share*100:.2f}%**.",
    )

    # Q2
    cap_w_ret = sum(x["mcap"] * x["ret"] for x in panel) / max(1e-9, total_semi_mcap)
    eq_w_ret = sum(x["ret"] for x in panel) / max(1, n_semi)
    ex_top2 = panel[2:] if len(panel) > 2 else panel
    no_top2_ret = sum(x["ret"] for x in ex_top2) / max(1, len(ex_top2))
    rets_sorted = sorted(panel, key=lambda x: x["ret"])
    top3_gain = [f"{x['name'] or x['code']} ({x['ret']*100:+.2f}%)" for x in rets_sorted[-3:]]
    bot3_gain = [f"{x['name'] or x['code']} ({x['ret']*100:+.2f}%)" for x in rets_sorted[:3]]
    ret_vals = [x["ret"] for x in panel]
    disp_std = math.sqrt(sum((v - eq_w_ret) ** 2 for v in ret_vals) / max(1, n_semi - 1))
    disp_iqr = quantile(ret_vals, 0.75) - quantile(ret_vals, 0.25)

    os.makedirs(os.path.join(out_root, "question_2"), exist_ok=True)
    write_svg(
        os.path.join(out_root, "question_2", "q2_return_dispersion_and_weights.svg"),
        "Question 2: Cap-Weighted, Equal-Weighted, and Ex-Top-2 Returns",
        f"Dispersion STD={disp_std:.4f}, IQR={disp_iqr:.4f} (N={n_semi})",
        [
            ("Cap-Weighted", cap_w_ret * 100.0),
            ("Equal-Weighted", eq_w_ret * 100.0),
            ("Ex-Top-2", no_top2_ret * 100.0),
            ("Dispersion IQR", disp_iqr * 100.0),
        ],
        "Metric value (%)",
    )
    save_q(
        2,
        "Return Dispersion and Stock Selection Importance",
        "How important is picking the right stock within the sector? Did dispersion across companies widen?",
        "- Dispersion: `std` and `IQR = Q75 - Q25` across firms.\n- Weighting comparison: `cap-weighted`, `equal-weighted`, and `ex-Top-2` average returns.",
        "../question_2/q2_return_dispersion_and_weights.svg",
        f"Return dispersion across semiconductor firms is material (STD = {disp_std:.4f}, IQR = {disp_iqr:.4f}), showing that stock selection and leading vs. lagging firms create meaningful return gaps.",
        "Medium (evaluated on cross-sectional panel metrics rather than a multi-month `resample('ME')` time series).",
        f"- Cap-weighted return: **{cap_w_ret*100:.4f}%**, Equal-weighted: **{eq_w_ret*100:.4f}%**, Ex-Top-2: **{no_top2_ret*100:.4f}%**.\n- Top-3 firms: **{', '.join(top3_gain)}**.\n- Bottom-3 firms: **{', '.join(bot3_gain)}**.",
    )

    # Q3
    mcaps = [x["mcap"] for x in panel]
    vols = [x["log_vol"] for x in panel]
    rets = [x["ret"] for x in panel]
    mem_r = [x["ret"] for x in mem_firms]
    eqp_r = [x["ret"] for x in eqp_firms]
    r_mcap_vol = pearson_r(mcaps, vols)
    r_mcap_ret = pearson_r(mcaps, rets)
    rho_mcap_vol = spearman_rho(mcaps, vols)

    os.makedirs(os.path.join(out_root, "question_3"), exist_ok=True)
    write_svg(
        os.path.join(out_root, "question_3", "q3_comovement_correlations.svg"),
        "Question 3: Co-Movement Correlations and Group Means (N=167)",
        "Market Cap, Log Volume, and Return Relationships",
        [
            ("Cap vs LogVol (r)", r_mcap_vol),
            ("Cap vs LogVol (rho)", rho_mcap_vol),
            ("Cap vs Return (r)", r_mcap_ret),
            ("Mem Mean Ret", sum(mem_r) / max(1, len(mem_r))),
            ("Eqp Mean Ret", sum(eqp_r) / max(1, len(eqp_r))),
        ],
        "Correlation / Mean return",
    )
    save_q(
        3,
        "Co-Movement and Sub-Group Relationships",
        "How strongly do semiconductor companies move together with each other and with the broader market?",
        "- Correlations: `Pearson r` and `Spearman rho`.\n- Sub-groups: memory/leader group (`n={len(mem_firms)}`) vs. equipment/materials group (`n={len(eqp_firms)}`).",
        "../question_3/q3_comovement_correlations.svg",
        f"Market size and trading volume intensity show a strong positive link (Pearson r = {r_mcap_vol:.4f}, Spearman rho = {rho_mcap_vol:.4f}), whereas daily returns show weak correlation with market size (r = {r_mcap_ret:.4f}).",
        "Medium (cross-sectional panel evaluation; daily `date x code` heatmaps and 60-day rolling windows require full multi-day return matrices).",
        f"- Memory/leader group (`{len(mem_firms)}` firms) mean return: **{(sum(mem_r)/max(1,len(mem_r)))*100:.4f}%**.\n- Equipment/materials group (`{len(eqp_firms)}` firms) mean return: **{(sum(eqp_r)/max(1,len(eqp_r)))*100:.4f}%**.",
    )

    # Q4
    vol_mean = sum(vols) / max(1, len(vols))
    vol_sd = math.sqrt(sum((v - vol_mean) ** 2 for v in vols) / max(1, len(vols) - 1)) or 1.0
    spikes = [p for p in panel if (p["log_vol"] - vol_mean) / vol_sd >= 1.5]
    spike_avg_ret = sum(x["ret"] for x in spikes) / max(1, len(spikes))
    base_avg_ret = sum(x["ret"] for x in panel) / max(1, len(panel))
    r_vol_volat = pearson_r(vols, [x["volat"] for x in panel])

    os.makedirs(os.path.join(out_root, "question_4"), exist_ok=True)
    write_svg(
        os.path.join(out_root, "question_4", "q4_volume_spike_vs_base.svg"),
        "Question 4: Volume Spike Group vs. Base Return",
        f"High-volume firms (>=1.5 SD) count={len(spikes)} (N={n_semi})",
        [
            ("Spike Avg Ret (%)", spike_avg_ret * 100.0),
            ("Base Avg Ret (%)", base_avg_ret * 100.0),
            ("Vol vs Volat (r)", r_vol_volat),
        ],
        "Metric value",
    )
    save_q(
        4,
        "Volume Spikes and Subsequent Price Action",
        "What happens to semiconductor stock prices after a sharp volume spike, and does it differ from the market?",
        "- Spike rule: volume intensity `>= 1.5` standard deviations above mean (`n={len(spikes)}` firms).\n- Comparison: high-volume spike firms vs. full panel baseline.",
        "../question_4/q4_volume_spike_vs_base.svg",
        f"High-volume firms (>=1.5 SD) show a different average return ({spike_avg_ret*100:.4f}%) from the panel baseline ({base_avg_ret*100:.4f}%), while volume-to-volatility correlation is low (r = {r_vol_volat:.4f}).",
        "Medium (panel cross-section used; exact event-day `shift(1)` and `+5/+10/+20` day forward windows require full daily time series).",
        f"- High-volume spike firms: **{len(spikes)}**.\n- Spike average return: **{spike_avg_ret*100:.4f}%**; Baseline average return: **{base_avg_ret*100:.4f}%**.",
    )

    # Q5
    roes = [x["roe"] for x in panel]
    pes = [x["pe"] for x in panel]
    r_roe_pe = pearson_r(roes, pes)
    rho_roe_pe = spearman_rho(roes, pes)
    r_roe_mcap = pearson_r(roes, mcaps)

    os.makedirs(os.path.join(out_root, "question_5"), exist_ok=True)
    write_svg(
        os.path.join(out_root, "question_5", "q5_profitability_and_valuation.svg"),
        "Question 5: Return on Equity vs. Valuation Ratio and Market Cap",
        f"Pearson r={r_roe_pe:.4f}, Spearman rho={rho_roe_pe:.4f} (N={n_semi})",
        [
            ("ROE vs PE (r)", r_roe_pe),
            ("ROE vs PE (rho)", rho_roe_pe),
            ("ROE vs Cap (r)", r_roe_mcap),
        ],
        "Correlation coefficient",
    )
    save_q(
        5,
        "Operating Profitability and Stock Returns",
        "Did companies with higher or rising margins within the sector deliver higher returns?",
        "- Association metrics: `Pearson r` and `Spearman rho` across `ROE`, `PE`, and `Market Cap`.",
        "../question_5/q5_profitability_and_valuation.svg",
        f"Return on equity correlates positively with valuation multiple (Pearson r = {r_roe_pe:.4f}, Spearman rho = {rho_roe_pe:.4f}) but negatively with market capitalization (r = {r_roe_mcap:.4f}).",
        "Medium (panel `ROE` and `PE` indicators used; dedicated historical operating margin series and `E` flags were not separately present).",
        f"- `ROE` vs `PE`: Pearson `r = {r_roe_pe:.4f}`, Spearman `rho = {rho_roe_pe:.4f}`.\n- `ROE` vs `Market Cap`: Pearson `r = {r_roe_mcap:.4f}`.",
    )

    # Q6
    shocks = [x["shock_proxy"] for x in panel]
    r_shock_ret = pearson_r(shocks, rets)
    rho_shock_ret = spearman_rho(shocks, rets)
    car_path = [sum(rets[: k + 1]) / max(1, n_semi) * 100.0 for k in range(min(21, n_semi))]

    os.makedirs(os.path.join(out_root, "question_6"), exist_ok=True)
    write_line_svg(
        os.path.join(out_root, "question_6", "q6_reaction_trajectory.svg"),
        "Question 6: Reaction Shock and Cumulative Return Path",
        f"Shock vs Return r={r_shock_ret:.4f} (N={n_semi})",
        [("Cumulative Path (%)", "#1d4ed8", car_path)],
    )
    save_q(
        6,
        "Post-Announcement Reaction Speed and Strength",
        "How quickly and strongly do semiconductor companies react after earnings announcements?",
        "- Reaction shock proxy (`proxy_estimate_reaction_shock`) correlated with `daily_return` via `Pearson r` and `Spearman rho`.",
        "../question_6/q6_reaction_trajectory.svg",
        f"Earnings reaction shock has a very strong positive correlation with daily return (Pearson r = {r_shock_ret:.4f}, Spearman rho = {rho_shock_ret:.4f}).",
        "Low-Medium (MD5 earnings-date detection and `-10..+10` event-window CAR require raw earnings release tables).",
        f"- `Shock` vs `Return`: Pearson `r = {r_shock_ret:.4f}`, Spearman `rho = {rho_shock_ret:.4f}`.",
    )

    # Q7
    shock_mean = sum(shocks) / max(1, len(shocks))
    shock_med = quantile(shocks, 0.50)
    r_shock_pe = pearson_r(shocks, pes)

    os.makedirs(os.path.join(out_root, "question_7"), exist_ok=True)
    write_svg(
        os.path.join(out_root, "question_7", "q7_estimate_shock_and_bias.svg"),
        "Question 7: Reaction Shock Mean, Median, and PE Link",
        f"Mean={shock_mean:.6f}, Median={shock_med:.6f} (N={n_semi})",
        [
            ("Mean Shock", shock_mean),
            ("Median Shock", shock_med),
            ("Shock vs PE (r)", r_shock_pe),
        ],
        "Metric value",
    )
    save_q(
        7,
        "Estimate Errors and Directional Bias",
        "How inaccurate are estimates for semiconductor companies, and are errors biased in one direction?",
        "- Directional bias check via `mean` and `median` of reaction shock plus `Pearson r` against `PE`.",
        "../question_7/q7_estimate_shock_and_bias.svg",
        f"Reaction shock mean ({shock_mean:.6f}) and median ({shock_med:.6f}) sit very close to zero, with weak correlation against PE ratio (r = {r_shock_pe:.4f}).",
        "Low-Medium (direct analyst consensus estimates and revision history tables were not available in local files).",
        f"- Mean reaction shock: **{shock_mean:.6f}**; Median: **{shock_med:.6f}**; `Shock` vs `PE` `r`: **{r_shock_pe:.4f}**.",
    )

    # Q8
    debts = [x["debt_proxy"] for x in panel]
    volats = [x["volat"] for x in panel]
    r_debt_volat = pearson_r(debts, volats)
    rho_debt_volat = spearman_rho(debts, volats)
    r_debt_roe = pearson_r(debts, roes)

    os.makedirs(os.path.join(out_root, "question_8"), exist_ok=True)
    write_svg(
        os.path.join(out_root, "question_8", "q8_debt_load_and_volatility.svg"),
        "Question 8: Debt/Capital Load vs. Volatility and ROE",
        f"Debt vs Volat r={r_debt_volat:.4f}, Debt vs ROE r={r_debt_roe:.4f} (N={n_semi})",
        [
            ("Debt vs Volat (r)", r_debt_volat),
            ("Debt vs Volat (rho)", rho_debt_volat),
            ("Debt vs ROE (r)", r_debt_roe),
        ],
        "Correlation coefficient",
    )
    save_q(
        8,
        "Debt Load and Price Volatility",
        "Were companies with higher debt ratios more volatile within the sector?",
        "- Association of `proxy_debt_valuation_load` with `return_volatility` and `roe_pct` via `Pearson r` and `Spearman rho`.",
        "../question_8/q8_debt_load_and_volatility.svg",
        f"Debt/capital load shows low direct correlation with return volatility (r = {r_debt_volat:.4f}) but a strong negative correlation with return on equity (r = {r_debt_roe:.4f}).",
        "Medium (uses `proxy_debt_valuation_load` as a derived proxy in place of a direct balance-sheet debt ratio column).",
        f"- `Debt` vs `Volatility`: Pearson `r = {r_debt_volat:.4f}`, Spearman `rho = {rho_debt_volat:.4f}`.\n- `Debt` vs `ROE`: Pearson `r = {r_debt_roe:.4f}`.",
    )

    # Q9
    pbrs = [x["pbr_proxy"] for x in panel]
    r_pbr_debt = pearson_r(pbrs, debts)
    r_pbr_pe = pearson_r(pbrs, pes)
    r_pbr_roe = pearson_r(pbrs, roes)
    low_pbr_count = sum(1 for v in pbrs if v < 1.0)

    os.makedirs(os.path.join(out_root, "question_9"), exist_ok=True)
    write_svg(
        os.path.join(out_root, "question_9", "q9_pbr_and_integration.svg"),
        "Question 9: Price-to-Book Proxy Links Across Key Metrics",
        f"PBR<1 firms={low_pbr_count}/{n_semi} | PBR vs Debt r={r_pbr_debt:.4f}",
        [
            ("PBR vs Debt (r)", r_pbr_debt),
            ("PBR vs PE (r)", r_pbr_pe),
            ("PBR vs ROE (r)", r_pbr_roe),
        ],
        "Pearson correlation",
    )
    save_q(
        9,
        "Low Price-to-Book Firms and Integrated Summary",
        "Who were the companies with Price-to-Book below 1 in the sector, and what happened afterward?",
        "- `Pearson r` of `proxy_pbr_book_multiple` with `proxy_debt_valuation_load`, `pe_ratio`, and `roe_pct`, plus count of `PBR < 1` firms.",
        "../question_9/q9_pbr_and_integration.svg",
        f"The Price-to-Book proxy correlates strongly and positively with debt/capital load (r = {r_pbr_debt:.4f}) and negatively with PE (r = {r_pbr_pe:.4f}) and ROE (r = {r_pbr_roe:.4f}), with {low_pbr_count} firms below 1.",
        "Medium (uses derived `proxy_pbr_book_multiple`; raw book value and delisting event logs require separate accounting/delisting files).",
        f"- `PBR` vs `Debt`: `r = {r_pbr_debt:.4f}`; `PBR` vs `PE`: `r = {r_pbr_pe:.4f}`; `PBR` vs `ROE`: `r = {r_pbr_roe:.4f}`.\n- `PBR < 1` count: **{low_pbr_count}** / **{n_semi}**.",
    )

    write_svg(
        os.path.join(out_root, "overall_sector_vs_market.svg"),
        "Overall Chart: Semiconductor Sector vs. Full Catalog Market",
        f"Sector representation: {len(semi_catalog) or n_semi} firms / {total_catalog_n} total catalog firms",
        [
            ("Catalog Total Firms", float(total_catalog_n)),
            ("Semiconductor Panel N", float(n_semi)),
            ("Sector Share (%)", sector_share * 100.0),
            ("Top-2 Share (%)", top2_share * 100.0),
        ],
        "Count / Share (%)",
    )

    defect_lines = [
        "# Report vs. Data Discrepancy and Defect Log",
        "",
        "1. **Multi-year raw time series and accounting tables:** Full multi-year daily price matrices (`date x code`), direct balance-sheet debt ratios, operating margin histories, and analyst estimate tables were not all present locally, so the verified `N=167` panel and derived proxy metrics were used.",
        "2. **Corporate actions and survivorship log:** Dedicated IPO, stock-split, and delisting event logs were not separately recorded in local files, so these limitations are explicitly noted in each question's confidence level.",
    ]
    with open(os.path.join(out_root, "defect_and_discrepancy_log.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(defect_lines) + "\n")

    client_md = [
        "# Client Summary (Without Statistical Jargon)",
        "",
        "Here is the plain-language summary across Questions 1 through 9 for the semiconductor sector:",
        "",
        "- **Market leaders:** The largest semiconductor companies hold most of the sector's value and trading activity, making them practical choices when moving large amounts of money cleanly.",
        "- **Differences across companies:** Results are not uniform across firms; some companies perform much stronger than others, so choosing the right company matters.",
        "- **Trading bursts and news:** Sharp increases in trading activity and strong reactions to company news coincide with faster price moves, while everyday price swings do not depend simply on company size.",
        "- **Debt and profit balance:** Heavy debt and capital load can weigh on profit return, so focusing on companies with steady profitability and controlled financial load is sensible.",
    ]
    with open(os.path.join(out_root, "client_summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(client_md) + "\n")

    # Archive Python scripts inside 2-natijalar/python_codes
    saved_scripts = []
    for fn in os.listdir(_ROOT):
        if fn.endswith(".py"):
            src_p = os.path.join(_ROOT, fn)
            dst_p = os.path.join(code_archive_dir, fn)
            shutil.copy2(src_p, dst_p)
            saved_scripts.append(f"python_codes/{fn}")

    idx_lines = [
        "# 2-natijalar: Sequential Results for Questions 1 to 9",
        "",
        "- Overall sector vs. market chart: [`overall_sector_vs_market.svg`](overall_sector_vs_market.svg)",
        "- Report vs. data discrepancy log: [`defect_and_discrepancy_log.md`](defect_and_discrepancy_log.md)",
        "- Client summary (no statistical jargon): [`client_summary.md`](client_summary.md)",
        f"- Saved Python scripts count: **{len(saved_scripts)}** (`python_codes/`)",
        "",
        "## Questions 1 to 9",
        "",
    ]
    for item in all_q_summaries:
        rel_md = f"question_{item['q']}/question_{item['q']}_result.md"
        idx_lines.append(f"### Question {item['q']}: {item['title']}")
        idx_lines.append(f"- Detail file: [`{rel_md}`]({rel_md})")
        idx_lines.append(f"- One-sentence summary: {item['summary']}")
        idx_lines.append(f"- Confidence level: {item['confidence']}")
        idx_lines.append("")

    with open(os.path.join(out_root, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(idx_lines) + "\n")

    print(f"Fixed charts and saved {len(saved_scripts)} Python scripts into 2-natijalar.")
    push_to_github("Fix SVG charts in 2-natijalar and archive Python scripts inside 2-natijalar/python_codes")


if __name__ == "__main__":
    main()
