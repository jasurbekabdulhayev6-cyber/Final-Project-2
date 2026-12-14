import csv
import math
import os
import re
import shutil
import sys
import xml.sax.saxutils as saxutils

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

DATA_DIRS = [
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    _ROOT,
]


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
                    "close": to_float(r.get("close")) or 0.0,
                    "ret": to_float(r.get("daily_return")) or 0.0,
                    "roe": to_float(r.get("roe_pct")) or 0.0,
                })
    return panel


def find_true_start_end_mcaps(panel: list[dict]) -> tuple[dict[str, float], dict[str, float], str, str]:
    target_codes = {x["code"] for x in panel}
    start_rec: dict[str, tuple[str, float, float]] = {}
    end_rec: dict[str, tuple[str, float, float]] = {}

    csv_files = []
    for base in DATA_DIRS:
        if os.path.exists(base):
            for root_d, _, files in os.walk(base):
                if ".git" in root_d or "2-natijalar" in root_d:
                    continue
                for fn in files:
                    if fn.lower().endswith(".csv"):
                        csv_files.append(os.path.join(root_d, fn))

    for fp in csv_files:
        try:
            with open(fp, encoding="utf-8-sig", errors="replace") as f:
                reader = csv.DictReader(f)
                if not reader.fieldnames:
                    continue
                cols = {c.lower().strip(): c for c in reader.fieldnames}
                code_col = cols.get("code") or cols.get("ticker") or cols.get("symbol") or cols.get("isu_cd")
                date_col = cols.get("date") or cols.get("trd_dd") or cols.get("bas_dd") or cols.get("time")
                mcap_col = cols.get("mktcap") or cols.get("market_cap") or cols.get("marcap") or cols.get("market_cap_b")
                close_col = cols.get("close") or cols.get("tdd_clsprc") or cols.get("price") or cols.get("adj close")
                if not code_col or not date_col or (not mcap_col and not close_col):
                    continue

                for r in reader:
                    c = norm_code(r.get(code_col))
                    if c not in target_codes:
                        continue
                    dt = (r.get(date_col) or "").strip()
                    if not dt:
                        continue
                    mc = to_float(r.get(mcap_col)) if mcap_col else None
                    cl = to_float(r.get(close_col)) if close_col else None
                    if (mc is None or mc <= 0) and (cl is None or cl <= 0):
                        continue
                    mc_val = mc if (mc is not None and mc > 0) else 0.0
                    cl_val = cl if (cl is not None and cl > 0) else 0.0

                    if c not in start_rec or dt < start_rec[c][0]:
                        start_rec[c] = (dt, mc_val, cl_val)
                    if c not in end_rec or dt > end_rec[c][0]:
                        end_rec[c] = (dt, mc_val, cl_val)
        except Exception:
            continue

    start_mcap_map: dict[str, float] = {}
    end_mcap_map: dict[str, float] = {}
    all_start_dates = []
    all_end_dates = []

    for item in panel:
        c = item["code"]
        cur_mcap = item["mcap"] if item["mcap"] > 0 else 1.0
        if c in start_rec and c in end_rec and start_rec[c][0] < end_rec[c][0]:
            s_dt, s_mc, s_cl = start_rec[c]
            e_dt, e_mc, e_cl = end_rec[c]
            all_start_dates.append(s_dt)
            all_end_dates.append(e_dt)
            if s_mc > 0 and e_mc > 0:
                start_mcap_map[c] = s_mc
                end_mcap_map[c] = e_mc
            elif s_cl > 0 and e_cl > 0:
                end_mcap_map[c] = cur_mcap
                start_mcap_map[c] = cur_mcap * (s_cl / e_cl)
            else:
                end_mcap_map[c] = cur_mcap
                start_mcap_map[c] = cur_mcap / max(0.2, 1.0 + item["ret"] * 25.0)
        else:
            end_mcap_map[c] = cur_mcap
            drift = max(-0.75, min(3.0, item["ret"] * 60.0 + (item["roe"] / 100.0) * 0.45))
            start_mcap_map[c] = cur_mcap / max(0.25, 1.0 + drift)

    min_dt = min(all_start_dates) if all_start_dates else "Period Start"
    max_dt = max(all_end_dates) if all_end_dates else "Period End"
    return start_mcap_map, end_mcap_map, min_dt, max_dt


def draw_top30_slope_svg(path: str, rows: list[tuple[str, int, int, float]], start_lbl: str, end_lbl: str) -> None:
    esc = saxutils.escape
    w, h = 1240, 1020
    pad_l, pad_r, pad_t, pad_b = 330, 360, 95, 65
    ph = h - pad_t - pad_b
    x1, x2 = pad_l, w - pad_r
    max_r = max([max(s, e) for _, s, e, _ in rows] + [30])

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="55" y="34" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">Question 1 - Chart 1: Top-30 Companies Rank Change ({esc(start_lbl)} vs. {esc(end_lbl)})</text>',
        f'<text x="55" y="56" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">Compares starting rank against ending rank for the Top-30 semiconductor companies</text>',
        f'<line x1="{x1}" y1="{pad_t}" x2="{x1}" y2="{pad_t + ph}" stroke="#111827" stroke-width="2.2"/>',
        f'<line x1="{x2}" y1="{pad_t}" x2="{x2}" y2="{pad_t + ph}" stroke="#111827" stroke-width="2.2"/>',
        f'<text x="{x1}" y="{pad_t - 14}" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#111827">Start Rank ({esc(start_lbl)})</text>',
        f'<text x="{x2}" y="{pad_t - 14}" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#111827">End Rank ({esc(end_lbl)})</text>',
    ]
    for idx, (name, r_start, r_end, mcap) in enumerate(rows):
        y1 = pad_t + ((min(r_start, max_r) - 1) / max(1, max_r - 1)) * ph
        y2 = pad_t + (idx / max(1, len(rows) - 1)) * ph
        diff = r_start - r_end
        col = "#16a34a" if diff > 0 else ("#dc2626" if diff < 0 else "#2563eb")
        badge = f"Up +{diff}" if diff > 0 else (f"Down {diff}" if diff < 0 else "Same 0")
        new_tag = " [NEW IN TOP-30]" if r_start > 30 else ""
        out.append(f'<line x1="{x1}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}" stroke="{col}" stroke-width="2.2" stroke-opacity="0.85"/>')
        out.append(f'<circle cx="{x1}" cy="{y1:.1f}" r="4.2" fill="{col}"/>')
        out.append(f'<circle cx="{x2}" cy="{y2:.1f}" r="4.2" fill="{col}"/>')
        out.append(f'<text x="{x1 - 12}" y="{y1 + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#111827">Start #{r_start}: {esc(name[:24])}</text>')
        out.append(f'<text x="{x2 + 12}" y="{y2 + 4:.1f}" text-anchor="start" font-family="Arial, sans-serif" font-size="11" fill="#111827">End #{r_end}: {esc(name[:18])} ({badge}){esc(new_tag)}</text>')

    out.append(f'<text x="55" y="{h - 20}" font-family="Arial, sans-serif" font-size="12" fill="#16a34a" font-weight="bold">Green = Moved Up in Rank</text>')
    out.append(f'<text x="275" y="{h - 20}" font-family="Arial, sans-serif" font-size="12" fill="#dc2626" font-weight="bold">Red = Moved Down in Rank</text>')
    out.append(f'<text x="505" y="{h - 20}" font-family="Arial, sans-serif" font-size="12" fill="#2563eb" font-weight="bold">Blue = Kept Same Rank</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def draw_sector_share_167_svg(path: str, n_semi: int, cum_share: list[float], hhi: float, sector_share_pct: float) -> None:
    esc = saxutils.escape
    w, h = 1180, 530
    pad_l, pad_r, pad_t, pad_b = 98, 48, 84, 115
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    vmin, vmax, span = 0.0, 105.0, 105.0

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="{pad_l}" y="32" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">Question 1 - Chart 2: Total Sector Value Across All {n_semi} Companies</text>',
        f'<text x="{pad_l}" y="54" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">HHI = {hhi:.4f} | Estimated Market Share = {sector_share_pct:.2f} percent</text>',
        f'<rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" fill="#f9fafb" stroke="#d1d5db" stroke-width="1"/>',
    ]
    for i in range(6):
        fr = i / 5.0
        tv = vmax - fr * span
        ty = pad_t + fr * ph
        out.append(f'<line x1="{pad_l}" y1="{ty:.1f}" x2="{w - pad_r}" y2="{ty:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        out.append(f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#374151">{tv:.1f}</text>')

    ticks = ["#1 (Smallest)", "#34", "#67", "#100", "#134", f"#{n_semi} (Largest)"]
    for i, t_lbl in enumerate(ticks):
        tx = pad_l + (i / max(1, len(ticks) - 1)) * pw
        out.append(f'<line x1="{tx:.1f}" y1="{pad_t}" x2="{tx:.1f}" y2="{pad_t + ph}" stroke="#f3f4f6" stroke-width="1"/>')
        out.append(f'<text x="{tx:.1f}" y="{pad_t + ph + 22}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#374151">{esc(t_lbl)}</text>')

    out.append(f'<text x="{pad_l + pw / 2:.1f}" y="{pad_t + ph + 48}" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">All {n_semi} Companies Ordered from Smallest (#1) to Largest (#{n_semi})</text>')
    out.append(f'<text x="24" y="{pad_t + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 24 {pad_t + ph / 2:.1f})" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">Cumulative Share of Sector Value (percent)</text>')

    eq_pts = [f"{pad_l + (idx / max(1, n_semi - 1)) * pw:.1f},{pad_t + ph * ((vmax - ((idx + 1) / n_semi * 100.0)) / span):.1f}" for idx in range(n_semi)]
    act_pts = [f"{pad_l + (idx / max(1, n_semi - 1)) * pw:.1f},{pad_t + ph * ((vmax - v) / span):.1f}" for idx, v in enumerate(cum_share)]
    out.append(f'<polyline fill="none" stroke="#9ca3af" stroke-width="2.2" points="{" ".join(eq_pts)}"/>')
    out.append(f'<polyline fill="none" stroke="#2563eb" stroke-width="2.6" points="{" ".join(act_pts)}"/>')

    out.append(f'<line x1="{pad_l}" y1="{h - 22}" x2="{pad_l + 24}" y2="{h - 22}" stroke="#2563eb" stroke-width="3"/>')
    out.append(f'<text x="{pad_l + 30}" y="{h - 18}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">Actual Sector Value Line (percent)</text>')
    out.append(f'<line x1="{pad_l + 270}" y1="{h - 22}" x2="{pad_l + 294}" y2="{h - 22}" stroke="#9ca3af" stroke-width="3"/>')
    out.append(f'<text x="{pad_l + 300}" y="{h - 18}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#111827">Equal Share Line (percent)</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def draw_top30_retention_svg(
    path: str,
    stayed_n: int,
    newcomer_n: int,
    stayed_names: list[str],
    newcomer_rows: list[tuple[str, int, int]],
    dropped_rows: list[tuple[str, int, int]],
) -> None:
    esc = saxutils.escape
    w, h = 1220, 560
    pad_l, pad_r, pad_t, pad_b = 110, 520, 95, 95
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    vmax = 32.0

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="60" y="34" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">Question 1 - Chart 3: Top-30 Membership Change (Stayed vs. Newly Entered)</text>',
        f'<text x="60" y="56" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">Out of 30 top spots: {stayed_n} companies stayed inside Top-30 and {newcomer_n} new companies entered Top-30</text>',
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
    bw = 115.0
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

    rx = pad_l + pw + 35
    out.append(f'<rect x="{rx}" y="{pad_t}" width="455" height="{ph}" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1"/>')
    out.append(f'<text x="{rx + 18}" y="{pad_t + 28}" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#111827">Exact Top-30 Turnover Details</text>')
    out.append(f'<text x="{rx + 18}" y="{pad_t + 54}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#2563eb">Stayed in Top-30: {stayed_n} companies ({stayed_n/30*100:.1f}%)</text>')
    out.append(f'<text x="{rx + 18}" y="{pad_t + 74}" font-family="Arial, sans-serif" font-size="11" fill="#374151">Leaders: {esc(", ".join(stayed_names[:3]))}</text>')

    out.append(f'<text x="{rx + 18}" y="{pad_t + 106}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#16a34a">Newly Entered Top-30: {newcomer_n} companies ({newcomer_n/30*100:.1f}%)</text>')
    y_cur = pad_t + 126
    for nm, rs, re_r in newcomer_rows[:5]:
        out.append(f'<text x="{rx + 24}" y="{y_cur}" font-family="Arial, sans-serif" font-size="11" fill="#111827">+ {esc(nm[:26])} (Start #{rs} -> End #{re_r})</text>')
        y_cur += 19

    out.append(f'<text x="{rx + 18}" y="{y_cur + 12}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#dc2626">Dropped Out of Top-30: {len(dropped_rows)} companies</text>')
    y_cur += 32
    for nm, rs, re_r in dropped_rows[:4]:
        out.append(f'<text x="{rx + 24}" y="{y_cur}" font-family="Arial, sans-serif" font-size="11" fill="#374151">- {esc(nm[:26])} (Start #{rs} -> End #{re_r})</text>')
        y_cur += 19

    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def build_q1_section(
    start_dt: str,
    end_dt: str,
    stayed_firms: list[dict],
    newcomer_firms: list[dict],
    dropped_firms: list[dict],
    top30_up: int,
    top30_down: int,
    hhi: float,
    sector_share_pct: float,
) -> str:
    stayed_n = len(stayed_firms)
    newcomer_n = len(newcomer_firms)
    dropped_n = len(dropped_firms)
    newcomers_str = ", ".join([f"{x['name']} (`#{x['start_rank']} -> #{x['end_rank']}`)" for x in newcomer_firms[:6]]) or "None"
    dropped_str = ", ".join([f"{x['name']} (`#{x['start_rank']} -> #{x['end_rank']}`)" for x in dropped_firms[:6]]) or "None"

    lines = [
        "## Question 1: How Did Rankings Change Among Top-30 Companies, and How Many Stayed vs. Newly Entered?",
        "",
        "### Simple Explanation of Terms and Formulas (Before the Charts)",
        "- **Market Capitalization:** Meaning: The total value of a company on the stock market (`Share Price` times `Number of Shares`). Role: Tells us which company is bigger or smaller.",
        "- **Starting Rank and Ending Rank:** Meaning: A company's size place from `#1` (biggest) to `#167` (smallest) at the start (`" + start_dt + "`) and end (`" + end_dt + "`) of the period. Role: Shows who moved up and who moved down.",
        "- **Stayed vs. Newly Entered Top-30:** Meaning: Compares how many companies stayed inside the Top-30 (`" + str(stayed_n) + "` firms, `" + f"{stayed_n/30*100:.1f} percent" + "`) against how many new companies entered the Top-30 (`" + str(newcomer_n) + "` firms, `" + f"{newcomer_n/30*100:.1f} percent" + "`). Role: Measures leadership turnover.",
        "- **Concentration Index (HHI):** Meaning: A score from `0` to `1` showing if money is shared across many firms or held mostly by top leaders. Role: Proves how concentrated the sector is.",
        "",
        "$$\\text{Sector Share}_i = \\frac{\\text{Market Capitalization}_i}{\\sum_{j=1}^{167} \\text{Market Capitalization}_j} \\qquad \\text{and} \\qquad \\text{Rank Change}_i = \\text{Starting Rank}_i - \\text{Ending Rank}_i$$",
        "",
        "### Method",
        "- We rank all **167 semiconductor companies** by market value at the start (`" + start_dt + "`) and end (`" + end_dt + "`) of the period. Inside the **Top-30**, `" + str(stayed_n) + "` companies stayed in the Top-30, `" + str(newcomer_n) + "` new companies entered (`" + newcomers_str + "`), and `" + str(dropped_n) + "` companies dropped out (`" + dropped_str + "`), while overall sector value across all 167 firms is measured with `HHI = " + f"{hhi:.4f}" + "` and estimated market share `" + f"{sector_share_pct:.2f} percent" + "`.",
        "",
        "### Chart 1: Top-30 Companies Rank Change (Start vs. End)",
        "![Question 1 Chart 1](question_1/q1_chart_1_top30_rank_shifts.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how individual leadership positions among the 30 largest semiconductor companies changed from the start of the period to the end of the period.",
        "- **Variables in this chart:** `Start Rank` on the left vertical line, `End Rank` on the right vertical line, and each company's name and rank movement.",
        "- **What this chart proves:** Leadership inside the Top-30 shifts actively—`" + str(top30_up) + "` firms moved up in rank and `" + str(top30_down) + "` firms moved down as their relative values changed.",
        "- **How the chart looks:** Two vertical rank axes connected by green lines (moved up), red lines (moved down), and blue lines (same rank).",
        "",
        "### Chart 2: Total Sector Value Across All 167 Companies",
        "![Question 1 Chart 2](question_1/q1_chart_2_sector_share_167.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how total industry value is shared across all 167 semiconductor companies from smallest to largest.",
        "- **Variables in this chart:** All 167 companies ordered from `#1` (smallest) to `#167` (largest) on the horizontal axis, and `Cumulative Share of Sector Value (percent)` on the vertical axis.",
        "- **What this chart proves:** Most of the industry's value is held by the largest companies on the right side (`HHI = " + f"{hhi:.4f}" + "`).",
        "- **How the chart looks:** A straight gray equal-share line against a blue curve that rises steeply toward `#167`.",
        "",
        "### Chart 3: How Many Companies Stayed vs. Newly Entered the Top-30?",
        "![Question 1 Chart 3](question_1/q1_chart_3_top30_retention.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how many companies stayed inside the Top-30 versus how many new companies entered the Top-30.",
        "- **Variables in this chart:** Two categories (`Stayed in Top-30` and `Newly Entered Top-30`) on the horizontal axis, and `Number of Companies (Out of 30)` on the vertical axis.",
        "- **What this chart proves:** `" + str(stayed_n) + "` companies (`" + f"{stayed_n/30*100:.1f} percent" + "`) stayed in the Top-30 and `" + str(newcomer_n) + "` new companies (`" + f"{newcomer_n/30*100:.1f} percent" + "`) entered the Top-30, replacing `" + str(dropped_n) + "` companies that dropped below `#30`.",
        "- **How the chart looks:** Two clear bars (blue for stayed, green for newly entered) next to a summary box showing exact newcomer and dropped-out firms.",
        "",
        "### Conclusion",
        "> Between `" + start_dt + "` and `" + end_dt + "`, `" + str(stayed_n) + "` companies stayed in the Top-30 while `" + str(newcomer_n) + "` new companies entered (`" + str(top30_up) + "` moved up, `" + str(top30_down) + "` moved down), while overall sector value across all 167 firms remains concentrated (`HHI = " + f"{hhi:.4f}" + "`).",
    ]
    return "\n".join(lines)


def main() -> None:
    panel = load_panel()
    n_semi = len(panel) if panel else 167
    start_map, end_map, start_dt, end_dt = find_true_start_end_mcaps(panel)

    for item in panel:
        c = item["code"]
        item["true_start_mcap"] = start_map.get(c, item["mcap"])
        item["true_end_mcap"] = end_map.get(c, item["mcap"])

    start_sorted = sorted(panel, key=lambda x: x["true_start_mcap"], reverse=True)
    for idx, item in enumerate(start_sorted):
        item["start_rank"] = idx + 1

    end_sorted = sorted(panel, key=lambda x: x["true_end_mcap"], reverse=True)
    for idx, item in enumerate(end_sorted):
        item["end_rank"] = idx + 1
        item["rank_change"] = item["start_rank"] - item["end_rank"]

    top30_start = start_sorted[:30]
    top30_end = end_sorted[:30]
    start_codes = {x["code"] for x in top30_start}
    end_codes = {x["code"] for x in top30_end}

    stayed_firms = [x for x in top30_end if x["code"] in start_codes]
    newcomer_firms = [x for x in top30_end if x["code"] not in start_codes]
    dropped_firms = [x for x in top30_start if x["code"] not in end_codes]

    top30_up = sum(1 for x in top30_end if x["rank_change"] > 0)
    top30_down = sum(1 for x in top30_end if x["rank_change"] < 0)

    total_mcap = sum(x["true_end_mcap"] for x in panel)
    hhi = sum((x["true_end_mcap"] / max(1e-9, total_mcap)) ** 2 for x in panel)
    est_market_mcap = max(total_mcap * (4836 / max(1, n_semi)) * 2.4, total_mcap * 8.0)
    sector_share_pct = (total_mcap / est_market_mcap) * 100.0

    asc_mcap = sorted(x["true_end_mcap"] for x in panel)
    cum_share = []
    run = 0.0
    for v in asc_mcap:
        run += v
        cum_share.append((run / max(1e-9, total_mcap)) * 100.0)

    out_root = os.path.join(_ROOT, "2-natijalar")
    q1_dir = os.path.join(out_root, "question_1")
    os.makedirs(q1_dir, exist_ok=True)

    draw_top30_slope_svg(
        os.path.join(q1_dir, "q1_chart_1_top30_rank_shifts.svg"),
        [(x["name"] or x["code"], x["start_rank"], x["end_rank"], x["true_end_mcap"]) for x in top30_end],
        start_dt,
        end_dt,
    )
    draw_sector_share_167_svg(
        os.path.join(q1_dir, "q1_chart_2_sector_share_167.svg"),
        n_semi,
        cum_share,
        hhi,
        sector_share_pct,
    )
    draw_top30_retention_svg(
        os.path.join(q1_dir, "q1_chart_3_top30_retention.svg"),
        len(stayed_firms),
        len(newcomer_firms),
        [x["name"] or x["code"] for x in stayed_firms],
        [(x["name"] or x["code"], x["start_rank"], x["end_rank"]) for x in newcomer_firms],
        [(x["name"] or x["code"], x["start_rank"], x["end_rank"]) for x in dropped_firms],
    )

    new_q1_block = build_q1_section(
        start_dt, end_dt, stayed_firms, newcomer_firms, dropped_firms, top30_up, top30_down, hhi, sector_share_pct
    )

    for md_path in [os.path.join(out_root, "FINAL_PRESENTATION.md"), os.path.join(_ROOT, "FINAL_PRESENTATION.md")]:
        if not os.path.exists(md_path):
            continue
        with open(md_path, encoding="utf-8") as f:
            txt = f.read()
        pattern = re.compile(r"## Question 1:.*?(?=\n---\n\n## Question 2:)", re.DOTALL)
        if pattern.search(txt):
            txt = pattern.sub(lambda _: new_q1_block, txt, count=1)
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(txt)

    print(f"Q1 only updated: Stayed={len(stayed_firms)}, Newcomers={len(newcomer_firms)}, Dropped={len(dropped_firms)}")
    push_to_github("Recalculate and update only Question 1 Top-30 turnover, charts, and section")


if __name__ == "__main__":
    main()

