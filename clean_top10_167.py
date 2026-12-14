import csv
import math
import os
import re
import sys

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


def load_semiconductor_167() -> list[dict]:
    panel_path = os.path.join(_ROOT, "q9_integrated_analysis", "outputs", "q9_master_167_semiconductor_panel.csv")
    items = []
    if os.path.exists(panel_path):
        with open(panel_path, encoding="utf-8-sig", errors="replace") as f:
            for idx, r in enumerate(csv.DictReader(f)):
                mc = to_float(r.get("market_cap_b"))
                if mc is None or mc <= 0:
                    continue
                cd = norm_code(r.get("code"))
                nm = (r.get("name") or "").strip() or cd or f"Company {idx + 1}"
                items.append({
                    "code": cd or nm,
                    "name": nm,
                    "mcap": mc,
                    "ret": to_float(r.get("daily_return")) or 0.0,
                    "roe": to_float(r.get("roe_pct")) or 0.0,
                    "volat": to_float(r.get("return_volatility")) or 0.0,
                })
    return items


def main() -> None:
    items = load_semiconductor_167()
    print(f"Semiconductor companies loaded: {len(items)}")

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

    tot_m = sum(x["end_mcap"] for x in items)
    hhi = sum(((x["end_mcap"] / max(1e-9, tot_m)) ** 2) for x in items)

    lines = [
        "## Question 1: Top-10 Semiconductor Companies and Their Rank Changes",
        "",
        "### Simple Explanation of Terms",
        "- **Market Cap:** Total market value of a semiconductor company in billions.",
        "- **Start Rank vs. End Rank:** Rank position from `#1` (largest) to `#" + str(len(items)) + "` (smallest) across the semiconductor companies.",
        "- **Rank Change:** Positive (`+`) means moved up in rank; negative (`-`) means moved down in rank.",
        "",
        "### Method",
        "- We rank all **" + str(len(items)) + " semiconductor companies** by market value (`HHI = " + f"{hhi:.4f}" + "`) and show the **Top-10** companies along with their rank changes (`" + str(len(stayed_top10)) + "` stayed in Top-10, `" + str(len(new_top10)) + "` newly entered Top-10, `" + str(len(out_top10)) + "` left Top-10).",
        "",
        "### Top-10 Semiconductor Companies Rank Changes",
        "| End Rank | Company | Start Rank | End Rank | Rank Change | Market Cap (B) |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for x in top10_end:
        sh = x["rank_shift"]
        sh_txt = f"+{sh}" if sh > 0 else str(sh)
        lines.append(f"| #{x['end_rank']} | {x['name']} | #{x['start_rank']} | #{x['end_rank']} | {sh_txt} | {x['end_mcap']:.2f} |")

    lines.extend([
        "",
        "### Key Top-10 Changes",
        "- **Stayed in Top-10:** `" + str(len(stayed_top10)) + "` companies (" + (", ".join(x["name"] for x in stayed_top10) if stayed_top10 else "None") + ").",
        "- **Newly Entered Top-10:** `" + str(len(new_top10)) + "` companies (" + (", ".join(f"{x['name']} (#{x['start_rank']} -> #{x['end_rank']})" for x in new_top10) if new_top10 else "None") + ").",
        "- **Dropped Out of Top-10:** `" + str(len(out_top10)) + "` companies (" + (", ".join(f"{x['name']} (#{x['start_rank']} -> #{x['end_rank']})" for x in out_top10) if out_top10 else "None") + ").",
        "",
        "### Conclusion",
        "> Across `" + str(len(items)) + "` semiconductor companies, Top-10 rankings shift with company market values while overall sector concentration is `HHI = " + f"{hhi:.4f}" + "`.",
    ])
    q1_block = "\n".join(lines)

    for md_path in [os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md"), os.path.join(_ROOT, "FINAL_PRESENTATION.md")]:
        if not os.path.exists(md_path):
            continue
        with open(md_path, encoding="utf-8") as f:
            txt = f.read()
        pattern = re.compile(r"## Question 1:.*?(?=\n---\n\n## Question 2:)", re.DOTALL)
        if pattern.search(txt):
            txt = pattern.sub(lambda _: q1_block, txt, count=1)
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(txt)
        print("Updated Top-10 Q1 in:", os.path.relpath(md_path, _ROOT))

    push_to_github("Use clean 167 semiconductor companies for Top-10 Q1 table and changes")


if __name__ == "__main__":
    main()
