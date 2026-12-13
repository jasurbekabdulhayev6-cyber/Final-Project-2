from collections import Counter
import csv
import glob
import json
import math
import os
import re
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

SCAN_ROOTS = [
    r"C:\Users\ABDURASUL_PC\Final-Project",
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    _ROOT,
]

FOCUS_SECTOR = "Semiconductors and semiconductor equipment"

DEBT_PATTERNS = (
    "debt", "leverage", "lev", "부채", "레버리지", "차입", "부채비율", "총차입금", "debt_ratio", "debt_to_equity"
)
ERR_PATTERNS = (
    "est_error", "estimate_error", "surprise", "err", "error", "reaction", "car", "bhar", "abret",
    "earnings_surprise", "eps_error", "오차", "서프라이즈", "반응", "초과수익"
)
VOL_PATTERNS = (
    "volatility", "vol", "std", "stdev", "sigma", "return", "ret", "daily_return",
    "변동성", "수익률", "표준편차"
)


def load_167_semiconductors() -> tuple[list[dict], int, dict[str, str]]:
    ext_root = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub"
    comp_path = os.path.join(ext_root, "all_kompany_information_codes", "all_kompany_information_codes.csv")

    companies = []
    total_catalog = 0
    key_to_code = {}

    if os.path.exists(comp_path):
        with open(comp_path, encoding="utf-8-sig", errors="replace") as f:
            for row in csv.DictReader(f):
                total_catalog += 1
                sec_en = (row.get("sector_en") or "").strip()
                if FOCUS_SECTOR.lower() in sec_en.lower():
                    item = dict(row)
                    companies.append(item)
                    canon = (
                        item.get("code_str")
                        or item.get("code")
                        or item.get("ticker")
                        or item.get("name_en")
                        or ""
                    ).strip()
                    if not canon:
                        continue
                    for k in ("code_str", "code", "ticker", "stock_code"):
                        val = (item.get(k) or "").strip()
                        if val:
                            key_to_code[val.lower()] = canon
                            key_to_code[val.lstrip("0").lower()] = canon
                    for k in ("name_en", "name", "company_name"):
                        val = (item.get(k) or "").strip()
                        if val and len(val) >= 3:
                            key_to_code[val.lower()] = canon

    return companies, total_catalog, key_to_code


def to_float(val: object) -> float | None:
    if val is None or isinstance(val, bool):
        return None
    s = str(val).strip().replace(",", "").replace("%", "")
    if not s or s.lower() in ("nan", "null", "none", "inf", "-inf", "na", "n/a"):
        return None
    try:
        x = float(s)
        if math.isfinite(x):
            return x
    except ValueError:
        return None
    return None


def match_col(fieldnames: list[str], patterns: tuple[str, ...]) -> str | None:
    for fn in fieldnames:
        low = fn.lower().strip()
        if any(p in low for p in patterns):
            return fn
    return None


def pearson_and_ols(xs: list[float], ys: list[float]) -> dict:
    n = len(xs)
    if n < 3:
        return {"n": n, "pearson_r": None, "r2": None, "slope": None, "intercept": None}
    mx = sum(xs) / n
    my = sum(ys) / n
    s_xx = sum((x - mx) ** 2 for x in xs)
    s_yy = sum((y - my) ** 2 for y in ys)
    s_xy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if s_xx <= 1e-15 or s_yy <= 1e-15:
        return {"n": n, "pearson_r": None, "r2": None, "slope": None, "intercept": None}
    r = s_xy / math.sqrt(s_xx * s_yy)
    slope = s_xy / s_xx
    intercept = my - slope * mx
    return {
        "n": n,
        "pearson_r": round(r, 6),
        "r2": round(r * r, 6),
        "slope": round(slope, 6),
        "intercept": round(intercept, 6),
    }


def detect_firm(text_or_row: dict | str, key_to_code: dict[str, str], code_col: str | None = None) -> str | None:
    if isinstance(text_or_row, dict):
        if code_col:
            raw_f = str(text_or_row.get(code_col) or "").strip().lower()
            if raw_f in key_to_code:
                return key_to_code[raw_f]
            if raw_f.lstrip("0") in key_to_code:
                return key_to_code[raw_f.lstrip("0")]
        for fk in ("code_str", "code", "ticker", "stock_code", "firm", "name_en", "name", "company_name"):
            fv = str(text_or_row.get(fk) or "").strip().lower()
            if fv in key_to_code:
                return key_to_code[fv]
            if fv.lstrip("0") in key_to_code:
                return key_to_code[fv.lstrip("0")]
        joined = " ".join(str(v or "") for v in text_or_row.values()).lower()
    else:
        joined = str(text_or_row).lower()

    # Check 6-digit stock codes first
    for m in re.findall(r"\b\d{6}\b", joined):
        if m in key_to_code:
            return key_to_code[m]
        if m.lstrip("0") in key_to_code:
            return key_to_code[m.lstrip("0")]
    return None


def scan_all_files(key_to_code: dict[str, str], exclude_dir: str) -> tuple[list[dict], list[dict], dict]:
    norm_excl = os.path.normcase(os.path.abspath(exclude_dir))
    all_files = set()
    for root in SCAN_ROOTS:
        if not os.path.exists(root):
            continue
        for p in glob.glob(os.path.join(root, "**", "*"), recursive=True):
            if os.path.isfile(p) and os.path.getsize(p) < 40_000_000:
                if not os.path.normcase(os.path.abspath(p)).startswith(norm_excl):
                    all_files.add(os.path.normpath(p))

    ext_counts = Counter()
    keyword_hits = {"debt": [], "err_or_reaction": [], "vol_or_return": []}
    observations = []
    source_stats = []

    for p in sorted(all_files):
        ext = os.path.splitext(p)[1].lower() or "<no_ext>"
        ext_counts[ext] += 1
        rel = os.path.relpath(p, r"C:\Users\ABDURASUL_PC")

        if ext == ".csv":
            try:
                with open(p, encoding="utf-8-sig", errors="replace") as f:
                    reader = csv.DictReader(f)
                    fns = [c for c in (reader.fieldnames or []) if c]
                    c_debt = match_col(fns, DEBT_PATTERNS)
                    c_err = match_col(fns, ERR_PATTERNS)
                    c_vol = match_col(fns, VOL_PATTERNS)
                    c_code = match_col(fns, ("code_str", "code", "ticker", "stock_code", "종목", "name", "company"))
                    if c_debt:
                        keyword_hits["debt"].append({"file": rel, "column": c_debt})
                    if c_err:
                        keyword_hits["err_or_reaction"].append({"file": rel, "column": c_err})
                    if c_vol:
                        keyword_hits["vol_or_return"].append({"file": rel, "column": c_vol})

                    if any((c_debt, c_err, c_vol)):
                        added = 0
                        for row in reader:
                            firm = detect_firm(row, key_to_code, c_code)
                            if not firm:
                                continue
                            d_val = to_float(row.get(c_debt)) if c_debt else None
                            e_val = to_float(row.get(c_err)) if c_err else None
                            v_val = to_float(row.get(c_vol)) if c_vol else None
                            if any(x is not None for x in (d_val, e_val, v_val)):
                                observations.append({
                                    "firm": firm,
                                    "source_file": rel,
                                    "debt": d_val,
                                    "est_or_reaction": e_val,
                                    "vol_or_ret": v_val,
                                })
                                added += 1
                        if added > 0:
                            source_stats.append({
                                "file": rel,
                                "format": "csv",
                                "rows": added,
                                "columns": [x for x in (c_debt, c_err, c_vol) if x],
                            })
            except OSError:
                continue

        elif ext == ".json":
            try:
                with open(p, encoding="utf-8", errors="replace") as f:
                    data = json.load(f)
                records = data if isinstance(data, list) else (data.get("records") or data.get("data") or data.get("rows") or [])
                if isinstance(records, list):
                    added = 0
                    matched_keys = set()
                    for rec in records:
                        if not isinstance(rec, dict):
                            continue
                        firm = detect_firm(rec, key_to_code)
                        if not firm:
                            continue
                        d_val = None
                        e_val = None
                        v_val = None
                        for rk, rv in rec.items():
                            rkl = str(rk).lower()
                            num = to_float(rv)
                            if num is None:
                                continue
                            if d_val is None and any(k in rkl for k in DEBT_PATTERNS):
                                d_val = num
                                matched_keys.add(rk)
                            elif e_val is None and any(k in rkl for k in ERR_PATTERNS):
                                e_val = num
                                matched_keys.add(rk)
                            elif v_val is None and any(k in rkl for k in VOL_PATTERNS):
                                v_val = num
                                matched_keys.add(rk)
                        if any(x is not None for x in (d_val, e_val, v_val)):
                            observations.append({
                                "firm": firm,
                                "source_file": rel,
                                "debt": d_val,
                                "est_or_reaction": e_val,
                                "vol_or_ret": v_val,
                            })
                            added += 1
                    if added > 0:
                        source_stats.append({
                            "file": rel,
                            "format": "json",
                            "rows": added,
                            "columns": sorted(matched_keys),
                        })
            except (OSError, ValueError):
                continue

        elif ext in (".txt", ".md", ".log", ".csv", ".tsv", ".py", ".ipynb"):
            try:
                with open(p, encoding="utf-8", errors="replace") as f:
                    txt = f.read()
                low_txt = txt.lower()
                has_d = any(k in low_txt for k in DEBT_PATTERNS)
                has_e = any(k in low_txt for k in ERR_PATTERNS)
                has_v = any(k in low_txt for k in VOL_PATTERNS)
                if has_d:
                    keyword_hits["debt"].append({"file": rel, "column": "<text_match>"})
                if has_e:
                    keyword_hits["err_or_reaction"].append({"file": rel, "column": "<text_match>"})
                if has_v:
                    keyword_hits["vol_or_return"].append({"file": rel, "column": "<text_match>"})
            except OSError:
                continue

    discovery_summary = {
        "total_scanned_files": len(all_files),
        "extension_counts": dict(ext_counts.most_common()),
        "keyword_file_matches": {
            "debt_count": len(keyword_hits["debt"]),
            "err_or_reaction_count": len(keyword_hits["err_or_reaction"]),
            "vol_or_return_count": len(keyword_hits["vol_or_return"]),
            "debt_files_sample": keyword_hits["debt"][:15],
            "err_or_reaction_files_sample": keyword_hits["err_or_reaction"][:15],
            "vol_or_return_files_sample": keyword_hits["vol_or_return"][:15],
        },
    }
    return observations, source_stats, discovery_summary


def main() -> None:
    q9_dir = os.path.join(_ROOT, "q9_integrated_analysis")
    outdir = os.path.join(q9_dir, "outputs")
    os.makedirs(outdir, exist_ok=True)

    companies, total_catalog, key_to_code = load_167_semiconductors()
    observations, source_stats, discovery = scan_all_files(key_to_code, outdir)

    by_firm = {}
    for obs in observations:
        by_firm.setdefault(obs["firm"], {"debt": [], "err_react": [], "vol_or_ret": []})
        if obs["debt"] is not None:
            by_firm[obs["firm"]]["debt"].append(obs["debt"])
        if obs["est_or_reaction"] is not None:
            by_firm[obs["firm"]]["err_react"].append(obs["est_or_reaction"])
        if obs["vol_or_ret"] is not None:
            by_firm[obs["firm"]]["vol_or_ret"].append(obs["vol_or_ret"])

    firm_table = []
    for firm, vals in sorted(by_firm.items()):
        firm_table.append({
            "firm": firm,
            "debt_mean": round(sum(vals["debt"]) / len(vals["debt"]), 6) if vals["debt"] else None,
            "est_or_reaction_mean": round(sum(vals["err_react"]) / len(vals["err_react"]), 6) if vals["err_react"] else None,
            "vol_or_ret_mean": round(sum(vals["vol_or_ret"]) / len(vals["vol_or_ret"]), 6) if vals["vol_or_ret"] else None,
            "n_debt": len(vals["debt"]),
            "n_err_react": len(vals["err_react"]),
            "n_vol_ret": len(vals["vol_or_ret"]),
        })

    numeric_csv_path = os.path.join(outdir, "q9_numeric_firm_table.csv")
    with open(numeric_csv_path, "w", newline="", encoding="utf-8-sig") as f:
        fields = ["firm", "debt_mean", "est_or_reaction_mean", "vol_or_ret_mean", "n_debt", "n_err_react", "n_vol_ret"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(firm_table)

    pairs_dv = [(r["debt_mean"], r["vol_or_ret_mean"]) for r in firm_table if r["debt_mean"] is not None and r["vol_or_ret_mean"] is not None]
    pairs_ev = [(r["est_or_reaction_mean"], r["vol_or_ret_mean"]) for r in firm_table if r["est_or_reaction_mean"] is not None and r["vol_or_ret_mean"] is not None]
    pairs_de = [(r["debt_mean"], r["est_or_reaction_mean"]) for r in firm_table if r["debt_mean"] is not None and r["est_or_reaction_mean"] is not None]

    rel_debt_vol = pearson_and_ols([a for a, _ in pairs_dv], [b for _, b in pairs_dv])
    rel_err_vol = pearson_and_ols([a for a, _ in pairs_ev], [b for _, b in pairs_ev])
    rel_debt_err = pearson_and_ols([a for a, _ in pairs_de], [b for _, b in pairs_de])

    market_counts = Counter(
        (r.get("market_en") or r.get("market") or "Unknown").strip() or "Unknown"
        for r in companies
    )
    share_pct = round((len(companies) / total_catalog) * 100, 4) if total_catalog else 0.0

    summary_path = os.path.join(outdir, "q9_complete_summary.json")
    existing = {}
    if os.path.exists(summary_path):
        with open(summary_path, encoding="utf-8") as f:
            existing = json.load(f)

    existing.update({
        "status": "multi_format_scan_and_recalculation_completed",
        "focus_sector": FOCUS_SECTOR,
        "companies_count": len(companies),
        "total_catalog_companies": total_catalog,
        "sector_share_pct": share_pct,
        "market_breakdown": dict(market_counts),
        "multi_format_discovery": discovery,
        "numeric_extraction": {
            "total_numeric_observations": len(observations),
            "source_files_with_numeric_rows": len(source_stats),
            "firms_with_numeric_metrics": len(firm_table),
            "source_files_detail": source_stats,
        },
        "empirical_relationships": {
            "debt_vs_volatility_or_return": rel_debt_vol,
            "est_error_or_reaction_vs_volatility_or_return": rel_err_vol,
            "debt_vs_est_error_or_reaction": rel_debt_err,
        },
        "firm_numeric_table_sample": firm_table[:50],
    })
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(existing, f, indent=2, ensure_ascii=False)

    print("Scanned files:", discovery["total_scanned_files"])
    print("Extensions:", discovery["extension_counts"])
    print("Keyword file matches:", {
        "debt": discovery["keyword_file_matches"]["debt_count"],
        "err_or_reaction": discovery["keyword_file_matches"]["err_or_reaction_count"],
        "vol_or_return": discovery["keyword_file_matches"]["vol_or_return_count"],
    })
    print("Extracted observations:", len(observations), "across", len(source_stats), "files", "and", len(firm_table), "firms")
    print("Debt vs Vol/Ret:", rel_debt_vol)
    print("EstErr/Reaction vs Vol/Ret:", rel_err_vol)
    print("Debt vs EstErr/Reaction:", rel_debt_err)
    push_to_github("Multi-format discovery and numeric recalculation for Q9")


if __name__ == "__main__":
    main()
