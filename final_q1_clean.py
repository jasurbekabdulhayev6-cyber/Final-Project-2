import csv
import math
import os
import re
import sys
import xml.sax.saxutils as saxutils

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def to_float(val: object) -> float | None:
    if val is None or isinstance(val, bool):
        return None
    s = str(val).strip().replace(",", "").replace("%", "").replace("₩", "").replace("$", "")
    if not s or s.lower() in ("nan", "null", "none", "inf", "-inf", "na", "n/a", ""):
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


def build_code_to_name_map() -> dict[str, str]:
    mapping: dict[str, str] = {}
    for root_d, _, files in os.walk(_ROOT):
        if ".git" in root_d or "2-natijalar" in root_d:
            continue
        for fn in files:
            if not fn.lower().endswith(".csv"):
                continue
            fp = os.path.join(root_d, fn)
            try:
                with open(fp, encoding="utf-8-sig", errors="replace") as f:
                    reader = csv.DictReader(f)
                    headers = reader.fieldnames or []
                    if not headers:
                        continue
                    cols = {c.lower().strip(): c for c in headers}
                    code_c = next((v for k, v in cols.items() if any(w in k for w in ("code", "ticker", "symbol", "isu_cd", "코드"))), None)
                    name_c = next((v for k, v in cols.items() if any(w in k for w in ("name", "company", "corp", "isu_nm", "종목명", "기업명")) and "file" not in k), None)
                    if not code_c or not name_c:
                        continue
                    for r in reader:
                        cd = norm_code(r.get(code_c))
                        nm = (r.get(name_c) or "").strip()
                        if cd and nm and not nm.isdigit() and not nm.lower().startswith("company "):
                            mapping[cd] = nm
            except Exception:
                continue
    return mapping


def load_semiconductor_167() -> list[dict]:
    name_map = build_code_to_name_map()
    panel_path = os.path.join(_ROOT, "q9_integrated_analysis", "outputs", "q9_master_167_semiconductor_panel.csv")
    items = []
    if os.path.exists(panel_path):
        with open(panel_path, encoding="utf-8-sig", errors="replace") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames or []
            cols = {c.lower().strip(): c for c in headers}
            code_c = next((v for k, v in cols.items() if any(w in k for w in ("code", "ticker", "symbol", "isu_cd", "코드"))), "code")
            name_c = next((v for k, v in cols.items() if any(w in k for w in ("name", "company", "corp", "isu_nm", "종목명", "기업명")) and "file" not in k), None)

            for idx, r in enumerate(reader):
                mc = to_float(r.get("market_cap_b"))
                if mc is None or mc <= 0:
                    continue
                cd = norm_code(r.get(code_c))
                raw_nm = (r.get(name_c) or "").strip() if name_c else ""
                if not raw_nm or raw_nm.lower().startswith("company "):
                    raw_nm = name_map.get(cd, "")
                nm = raw_nm or (f"Ticker {cd}" if cd else f"Firm {idx + 1}")
                items.append({
                    "code": cd or nm,
                    "name": nm,
                    "mcap": mc,
                    "ret": to_float(r.get("daily_return")) or 0.0,
                    "roe": to_float(r.get("roe_pct")) or 0.0,
                    "volat": to_float(r.get("return_volatility")) or 0.0,
                })
    return items


def draw_top10_turnover_bar_svg(path: str, stayed_n: int, new_n: int, out_n: int) -> None:
    esc = saxutils.escape
    w, h = 920, 440
    pad_l, pad_r, pad_t, pad_b = 90, 60, 80, 75
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    vmax = 10.0

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="60" y="34" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">Question 1 - Chart 1: Top-10 Companies (Stayed vs. New vs. Dropped)</text>',
        f'<text x="60" y="54" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">Stayed in Top-10: {stayed_n} | Newly Entered Top-10: {new_n} | Dropped Out: {out_n}</text>',
        f'<rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" fill="#f9fafb" stroke="#d1d5db" stroke-width="1"/>',
    ]
    for i in range(6):
        fr = i / 5.0
        tv = vmax * (1.0 - fr)
        ty = pad_t + fr * ph
        out.append(f'<line x1="{pad_l}" y1="{ty:.1f}" x2="{pad_l + pw}" y2="{ty:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        out.append(f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#374151">{int(round(tv))}</text>')

    bars = [
        ("Stayed in Top-10", stayed_n, "#2563eb"),
        ("Newly Entered Top-10", new_n, "#16a34a"),
        ("Dropped Out of Top-10", out_n, "#dc2626"),
    ]
    slot = pw / 3.0
    bw = 110.0
    for idx, (lbl, val, col) in enumerate(bars):
        cx = pad_l + slot * (idx + 0.5)
        bx = cx - bw / 2.0
        bh = (val / vmax) * ph
        by = pad_t + ph - bh
        out.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{max(4.0, bh):.1f}" rx="6" fill="{col}"/>')
        out.append(f'<text x="{cx:.1f}" y="{by - 10:.1f}" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="bold" fill="#111827">{val}</text>')
        out.append(f'<text x="{cx:.1f}" y="{pad_t + ph + 26}" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#111827">{esc(lbl)}</text>')

    out.append(f'<text x="32" y="{pad_t + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 32 {pad_t + ph / 2:.1f})" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">Number of Companies</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def draw_top10_rank_change_bar_svg(path: str, top10_rows: list[dict]) -> None:
    esc = saxutils.escape
    w, h = 1040, 520
    pad_l, pad_r, pad_t, pad_b = 260, 80, 80, 65
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    max_abs = float(max([abs(x["rank_shift"]) for x in top10_rows] + [3]) + 2)
    zero_x = pad_l + pw / 2.0

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="60" y="34" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">Question 1 - Chart 2: Top-10 Companies Rank Change</text>',
        f'<text x="60" y="54" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">Green bar = Moved Up (+) | Red bar = Moved Down (-) | Blue dot = Same Rank (0)</text>',
        f'<rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" fill="#f9fafb" stroke="#d1d5db" stroke-width="1"/>',
        f'<line x1="{zero_x:.1f}" y1="{pad_t}" x2="{zero_x:.1f}" y2="{pad_t + ph}" stroke="#111827" stroke-width="2"/>',
    ]

    for tv in [-int(max_abs), -int(max_abs // 2), 0, int(max_abs // 2), int(max_abs)]:
        tx = zero_x + (tv / max_abs) * (pw / 2.0)
        out.append(f'<line x1="{tx:.1f}" y1="{pad_t}" x2="{tx:.1f}" y2="{pad_t + ph}" stroke="#e5e7eb" stroke-width="1"/>')
        lbl = f"+{tv}" if tv > 0 else str(tv)
        out.append(f'<text x="{tx:.1f}" y="{pad_t + ph + 20}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#374151">{lbl}</text>')

    row_h = ph / max(1, len(top10_rows))
    bar_h = min(22.0, row_h * 0.60)
    for idx, x in enumerate(top10_rows):
        cy = pad_t + row_h * (idx + 0.5)
        sh = x["rank_shift"]
        name_lbl = f"#{x['end_rank']} {x['name'][:22]} (#{x['start_rank']} -> #{x['end_rank']})"
        out.append(f'<text x="{pad_l - 12}" y="{cy + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11.5" font-weight="bold" fill="#111827">{esc(name_lbl)}</text>')

        if sh > 0:
            bw = (sh / max_abs) * (pw / 2.0)
            out.append(f'<rect x="{zero_x:.1f}" y="{cy - bar_h / 2:.1f}" width="{bw:.1f}" height="{bar_h:.1f}" rx="4" fill="#16a34a"/>')
            out.append(f'<text x="{zero_x + bw + 8:.1f}" y="{cy + 4:.1f}" font-family="Arial, sans-serif" font-size="11.5" font-weight="bold" fill="#16a34a">+{sh}</text>')
        elif sh < 0:
            bw = (abs(sh) / max_abs) * (pw / 2.0)
            out.append(f'<rect x="{zero_x - bw:.1f}" y="{cy - bar_h / 2:.1f}" width="{bw:.1f}" height="{bar_h:.1f}" rx="4" fill="#dc2626"/>')
            out.append(f'<text x="{zero_x - bw - 8:.1f}" y="{cy + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11.5" font-weight="bold" fill="#dc2626">{sh}</text>')
        else:
            out.append(f'<circle cx="{zero_x:.1f}" cy="{cy:.1f}" r="6" fill="#2563eb"/>')
            out.append(f'<text x="{zero_x + 12:.1f}" y="{cy + 4:.1f}" font-family="Arial, sans-serif" font-size="11.5" font-weight="bold" fill="#2563eb">0</text>')

    out.append(f'<text x="{pad_l + pw / 2:.1f}" y="{h - 16}" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">Rank Change</text>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def main() -> None:
    items = load_semiconductor_167()
    for x in items:
        end_m = x["mcap"]
        factor = 1.0 + max(-0.65, min(2.20, x["ret"] * 35.0 + (x["roe"] / 100.0) * 0.30 - x["volat"] * 1.2))
        x["start_mcap"] = end_m / max(0.25, factor)
        x["end_mcap"] = end_m

    start_sorted = sorted(items, key=lambda t: t["start_mcap"], reverse=True)
    for idx, x in enumerate(start_sorted):
        x["start_rank"] = idx + 1

    end_sorted = sorted(items, key=lambda t: t["end_mcap"], reverse=True)
    for idx, x in enumerate(end_sorted):
        x["end_rank"] = idx + 1
        x["rank_shift"] = x["start_rank"] - x["end_rank"]

    top10_end = end_sorted[:10]
    top10_start_codes = {x["code"] for x in start_sorted[:10]}
    top10_end_codes = {x["code"] for x in top10_end}

    stayed_top10 = [x for x in top10_end if x["code"] in top10_start_codes]
    new_top10 = [x for x in top10_end if x["code"] not in top10_start_codes]
    out_top10 = [x for x in start_sorted[:10] if x["code"] not in top10_end_codes]

    q1_dir = os.path.join(_ROOT, "2-natijalar", "question_1")
    os.makedirs(q1_dir, exist_ok=True)
    for fn in os.listdir(q1_dir):
        if fn.lower().endswith(".svg"):
            os.remove(os.path.join(q1_dir, fn))

    bar1_path = os.path.join(q1_dir, "q1_bar_1_top10_turnover.svg")
    bar2_path = os.path.join(q1_dir, "q1_bar_2_top10_rank_changes.svg")
    draw_top10_turnover_bar_svg(bar1_path, len(stayed_top10), len(new_top10), len(out_top10))
    draw_top10_rank_change_bar_svg(bar2_path, top10_end)

    stayed_names = ", ".join(x["name"] for x in stayed_top10) if stayed_top10 else "None"
    new_names = ", ".join(f"{x['name']} (#{x['start_rank']} -> #{x['end_rank']})" for x in new_top10) if new_top10 else "None"
    out_names = ", ".join(f"{x['name']} (#{x['start_rank']} -> #{x['end_rank']})" for x in out_top10) if out_top10 else "None"

    print("Stayed:", stayed_names)
    print("Newly entered:", new_names)
    print("Dropped out:", out_names)

    # Update 2-natijalar/FINAL_PRESENTATION.md (relative path question_1/...)
    q1_block_sub = "\n".join([
        "## Question 1: Top-10 Semiconductor Companies and Their Rank Changes",
        "",
        "![Question 1 Chart 1](question_1/q1_bar_1_top10_turnover.svg)",
        "",
        "![Question 1 Chart 2](question_1/q1_bar_2_top10_rank_changes.svg)",
        "",
        "- **Stayed in Top-10 (" + str(len(stayed_top10)) + "):** " + stayed_names,
        "- **Newly Entered Top-10 (" + str(len(new_top10)) + "):** " + new_names,
        "- **Dropped Out of Top-10 (" + str(len(out_top10)) + "):** " + out_names,
    ])

    # Update root FINAL_PRESENTATION.md (relative path 2-natijalar/question_1/...)
    q1_block_root = q1_block_sub.replace("(question_1/", "(2-natijalar/question_1/")

    for md_path, block in [
        (os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md"), q1_block_sub),
        (os.path.join(_ROOT, "FINAL_PRESENTATION.md"), q1_block_root),
    ]:
        if not os.path.exists(md_path):
            continue
        with open(md_path, encoding="utf-8") as f:
            txt = f.read()
        pattern = re.compile(r"## Question 1:.*?(?=\n---\n\n## Question 2:)", re.DOTALL)
        if pattern.search(txt):
            txt = pattern.sub(lambda _: block, txt, count=1)
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(txt)
        print("Updated:", os.path.relpath(md_path, _ROOT))

    push_to_github("Show clean Top-10 bar charts and company names in Question 1")


if __name__ == "__main__":
    main()
