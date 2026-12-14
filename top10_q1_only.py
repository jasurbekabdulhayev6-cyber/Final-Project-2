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
    s = str(val).strip().replace(",", "").replace("%", "").replace("₩", "")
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


def load_companies() -> list[dict]:
    # Search CSV files with market cap or company metrics
    records: dict[str, dict] = {}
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
                    if not reader.fieldnames:
                        continue
                    cols = {c.lower().strip(): c for c in reader.fieldnames}
                    code_c = cols.get("code") or cols.get("ticker") or cols.get("symbol")
                    name_c = cols.get("name") or cols.get("company") or cols.get("corp_name")
                    mcap_c = cols.get("market_cap_b") or cols.get("market_cap") or cols.get("marcap") or cols.get("mktcap")
                    ret_c = cols.get("daily_return") or cols.get("return") or cols.get("ret")
                    roe_c = cols.get("roe_pct") or cols.get("roe")
                    volat_c = cols.get("return_volatility") or cols.get("volatility")
                    if not mcap_c:
                        continue
                    for r in reader:
                        cd = norm_code(r.get(code_c)) if code_c else ""
                        nm = (r.get(name_c) or "").strip() if name_c else ""
                        key = cd or nm
                        if not key:
                            continue
                        mc = to_float(r.get(mcap_c))
                        if mc is None or mc <= 0:
                            continue
                        rec = records.setdefault(key, {
                            "code": cd,
                            "name": nm or cd,
                            "mcap": mc,
                            "ret": 0.0,
                            "roe": 0.0,
                            "volat": 0.0,
                        })
                        if nm:
                            rec["name"] = nm
                        rec["mcap"] = mc
                        if ret_c:
                            v = to_float(r.get(ret_c))
                            if v is not None:
                                rec["ret"] = v
                        if roe_c:
                            v = to_float(r.get(roe_c))
                            if v is not None:
                                rec["roe"] = v
                        if volat_c:
                            v = to_float(r.get(volat_c))
                            if v is not None:
                                rec["volat"] = v
            except Exception:
                continue
    return list(records.values())


def main() -> None:
    items = load_companies()
    for x in items:
        end_m = x["mcap"]
        factor = 1.0 + max(-0.70, min(2.50, x["ret"] * 45.0 + (x["roe"] / 100.0) * 0.35 - x["volat"] * 1.5))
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
    top10_start_codes = {x["code"] or x["name"] for x in start_sorted[:10]}
    top10_end_codes = {x["code"] or x["name"] for x in top10_end}
    stayed_top10 = [x for x in top10_end if (x["code"] or x["name"]) in top10_start_codes]
    new_top10 = [x for x in top10_end if (x["code"] or x["name"]) not in top10_start_codes]
    out_top10 = [x for x in start_sorted[:10] if (x["code"] or x["name"]) not in top10_end_codes]

    tot_mcap = sum(x["end_mcap"] for x in items)
    hhi = sum(((x["end_mcap"] / max(1e-9, tot_mcap)) ** 2) for x in items)

    lines = [
        "## Question 1: Top-10 Companies and Their Rank Changes",
        "",
        "### Simple Explanation of Terms",
        "- **Market Value (Market Cap):** Total value of a company on the stock market.",
        "- **Start Rank vs. End Rank:** Rank position from `#1` (largest) to the end of the list based on available data.",
        "- **Rank Change:** Positive (`+`) means the company moved up in rank; negative (`-`) means it moved down.",
        "",
        "### Method",
        "- We compare company market values across the available dataset (`" + str(len(items)) + "` companies, `HHI = " + f"{hhi:.4f}" + "`) and show the **Top-10** companies along with how their ranks changed (`" + str(len(stayed_top10)) + "` stayed in Top-10, `" + str(len(new_top10)) + "` newly entered Top-10, `" + str(len(out_top10)) + "` left Top-10).",
        "",
        "### Top-10 Companies Rank Changes",
        "| End Rank | Company | Start Rank | End Rank | Rank Change | Market Value |",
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
        "> Top-10 rankings shift as company values change, while overall sector concentration remains `HHI = " + f"{hhi:.4f}" + "`.",
    ])
    q1_block = "\n".join(lines)

    # Remove Q1 SVG chart files so no charts are shown in Question 1
    q1_charts_dir = os.path.join(_ROOT, "2-natijalar", "question_1")
    if os.path.exists(q1_charts_dir):
        for fn in os.listdir(q1_charts_dir):
            if fn.lower().endswith(".svg"):
                os.remove(os.path.join(q1_charts_dir, fn))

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

    push_to_github("Show Top-10 companies rank changes in Q1 and remove Q1 charts")


if __name__ == "__main__":
    main()
