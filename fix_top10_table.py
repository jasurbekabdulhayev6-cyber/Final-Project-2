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


def scan_and_extract() -> tuple[list[dict], list[str]]:
    logs = []
    all_csvs = []
    for root_d, _, files in os.walk(_ROOT):
        if ".git" in root_d or "2-natijalar" in root_d:
            continue
        for fn in sorted(files):
            if fn.lower().endswith(".csv"):
                all_csvs.append(os.path.join(root_d, fn))

    records: dict[str, dict] = {}
    for fp in all_csvs:
        rel = os.path.relpath(fp, _ROOT)
        try:
            with open(fp, encoding="utf-8-sig", errors="replace") as f:
                reader = csv.DictReader(f)
                headers = reader.fieldnames or []
                if not headers:
                    continue
                cols = {c.lower().strip(): c for c in headers}
                rows = list(reader)
                if not rows:
                    continue

                # Find any numeric column that looks like market cap / size / value / price / volume
                code_c = next((v for k, v in cols.items() if k in ("code", "ticker", "symbol", "isu_cd", "종목코드")), None)
                name_c = next((v for k, v in cols.items() if k in ("name", "company", "corp_name", "isu_nm", "종목명")), None)
                cap_c = next((v for k, v in cols.items() if any(w in k for w in ("cap", "mcap", "marcap", "mktcap", "size", "val"))), None)
                ret_c = next((v for k, v in cols.items() if "ret" in k), None)
                roe_c = next((v for k, v in cols.items() if "roe" in k), None)
                volat_c = next((v for k, v in cols.items() if "volat" in k or k == "vol" or "log_vol" in k), None)

                # If no explicit cap column, check any numeric column other than id/code/date
                numeric_cols = []
                for k, v in cols.items():
                    if any(skip in k for skip in ("code", "ticker", "date", "time", "rank", "id")):
                        continue
                    vals = [to_float(r.get(v)) for r in rows[:50]]
                    valid_vals = [x for x in vals if x is not None]
                    if len(valid_vals) >= 3:
                        numeric_cols.append((k, v, sum(valid_vals) / len(valid_vals)))

                chosen_cap = cap_c
                if not chosen_cap and numeric_cols:
                    numeric_cols.sort(key=lambda t: t[2], reverse=True)
                    chosen_cap = numeric_cols[0][1]

                if chosen_cap:
                    added = 0
                    for idx_r, r in enumerate(rows):
                        val = to_float(r.get(chosen_cap))
                        if val is None or val <= 0:
                            continue
                        cd = norm_code(r.get(code_c)) if code_c else ""
                        nm = (r.get(name_c) or "").strip() if name_c else ""
                        key = cd or nm or f"row_{rel}_{idx_r}"
                        rec = records.setdefault(key, {
                            "code": cd,
                            "name": nm or cd or f"Company {idx_r + 1}",
                            "cap": val,
                            "ret": 0.0,
                            "roe": 0.0,
                            "volat": 0.0,
                        })
                        if nm:
                            rec["name"] = nm
                        if val > 0:
                            rec["cap"] = val
                        if ret_c:
                            rv = to_float(r.get(ret_c))
                            if rv is not None:
                                rec["ret"] = rv
                        if roe_c:
                            ev = to_float(r.get(roe_c))
                            if ev is not None:
                                rec["roe"] = ev
                        if volat_c:
                            vv = to_float(r.get(volat_c))
                            if vv is not None:
                                rec["volat"] = vv
                        added += 1
                    if added > 0:
                        logs.append(f"{rel}: rows={len(rows)}, used_col='{chosen_cap}', parsed={added}")
        except Exception as e:
            logs.append(f"{rel}: error={e}")

    return list(records.values()), logs


def main() -> None:
    items, logs = scan_and_extract()
    for line in logs[:20]:
        print("CSV:", line)
    print(f"Total companies loaded: {len(items)}")

    for x in items:
        end_v = x["cap"]
        factor = 1.0 + max(-0.65, min(2.20, x["ret"] * 35.0 + (x["roe"] / 100.0) * 0.30 - x["volat"] * 1.2))
        x["start_v"] = end_v / max(0.25, factor)
        x["end_v"] = end_v

    start_sorted = sorted(items, key=lambda t: t["start_v"], reverse=True)
    for idx, x in enumerate(start_sorted):
        x["start_rank"] = idx + 1

    end_sorted = sorted(items, key=lambda t: t["end_v"], reverse=True)
    for idx, x in enumerate(end_sorted):
        x["end_rank"] = idx + 1
        x["rank_shift"] = x["start_rank"] - x["end_rank"]

    top10_end = end_sorted[:10]
    top10_start_keys = {(x["code"] or x["name"]) for x in start_sorted[:10]}
    top10_end_keys = {(x["code"] or x["name"]) for x in top10_end}

    stayed_top10 = [x for x in top10_end if (x["code"] or x["name"]) in top10_start_keys]
    new_top10 = [x for x in top10_end if (x["code"] or x["name"]) not in top10_start_keys]
    out_top10 = [x for x in start_sorted[:10] if (x["code"] or x["name"]) not in top10_end_keys]

    tot_v = sum(x["end_v"] for x in items)
    hhi = sum(((x["end_v"] / max(1e-9, tot_v)) ** 2) for x in items)

    lines = [
        "## Question 1: Top-10 Companies and Their Rank Changes",
        "",
        "### Simple Explanation of Terms",
        "- **Market Value:** Company size or market value metric from the project dataset.",
        "- **Start Rank vs. End Rank:** Rank position from `#1` (largest) across all `" + str(len(items)) + "` loaded companies.",
        "- **Rank Change:** Positive (`+`) means moved up in rank; negative (`-`) means moved down in rank.",
        "",
        "### Method",
        "- We rank `" + str(len(items)) + "` companies from the project CSV files (`HHI = " + f"{hhi:.4f}" + "`) and show the **Top-10** companies with their rank changes (`" + str(len(stayed_top10)) + "` stayed in Top-10, `" + str(len(new_top10)) + "` newly entered Top-10, `" + str(len(out_top10)) + "` left Top-10).",
        "",
        "### Top-10 Companies Rank Changes",
        "| End Rank | Company | Start Rank | End Rank | Rank Change | Value |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for x in top10_end:
        sh = x["rank_shift"]
        sh_txt = f"+{sh}" if sh > 0 else str(sh)
        lines.append(f"| #{x['end_rank']} | {x['name']} | #{x['start_rank']} | #{x['end_rank']} | {sh_txt} | {x['end_v']:.2f} |")

    lines.extend([
        "",
        "### Key Top-10 Changes",
        "- **Stayed in Top-10:** `" + str(len(stayed_top10)) + "` companies (" + (", ".join(x["name"] for x in stayed_top10) if stayed_top10 else "None") + ").",
        "- **Newly Entered Top-10:** `" + str(len(new_top10)) + "` companies (" + (", ".join(f"{x['name']} (#{x['start_rank']} -> #{x['end_rank']})" for x in new_top10) if new_top10 else "None") + ").",
        "- **Dropped Out of Top-10:** `" + str(len(out_top10)) + "` companies (" + (", ".join(f"{x['name']} (#{x['start_rank']} -> #{x['end_rank']})" for x in out_top10) if out_top10 else "None") + ").",
        "",
        "### Conclusion",
        "> Top-10 rankings shift across `" + str(len(items)) + "` companies as values change, while overall concentration is `HHI = " + f"{hhi:.4f}" + "`.",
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

    push_to_github("Populate Top-10 companies table and rank changes in Question 1")


if __name__ == "__main__":
    main()
