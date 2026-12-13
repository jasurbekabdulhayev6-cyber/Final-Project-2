import csv
import glob
import json
import math
import os
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

ROOTS = [
    r"C:\Users\ABDURASUL_PC\Final-Project",
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    _ROOT,
]
TR_DIR = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT"
COMP_CSV = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\all_kompany_information_codes\all_kompany_information_codes.csv"
FOCUS_SECTOR = "Semiconductors and semiconductor equipment"

DEBT_ALIASES = ("debt_ratio", "debt", "leverage", "lev", "debt_equity", "d_e", "부채", "레버리지", "차입")
ERR_ALIASES = ("estimate_error", "est_error", "forecast_error", "surprise", "earnings_surprise", "reaction", "car", "bhar", "abret", "오차", "서프라이즈", "반응")
PBR_ALIASES = ("pbr", "pb_ratio", "price_to_book", "ptb", "bps", "book_value", "순자산", "장부가")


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


def pearson_and_ols(xs: list[float], ys: list[float]) -> dict:
    n = min(len(xs), len(ys))
    xs, ys = xs[:n], ys[:n]
    if n < 3:
        return {"n": n, "pearson_r": None, "r2": None, "slope": None, "intercept": None}
    mx, my = sum(xs) / n, sum(ys) / n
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


def load_167_scope() -> tuple[int, int]:
    semi, total = 0, 0
    if os.path.exists(COMP_CSV):
        with open(COMP_CSV, encoding="utf-8-sig", errors="replace") as f:
            for row in csv.DictReader(f):
                total += 1
                if FOCUS_SECTOR.lower() in (row.get("sector_en") or "").strip().lower():
                    semi += 1
    return semi, total


def parse_summary_csv(path: str) -> dict[str, dict[str, float]]:
    out = {}
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        reader = csv.DictReader(f)
        fns = reader.fieldnames or []
        label_col = fns[0] if fns else ""
        for row in reader:
            name = (row.get(label_col) or "").strip()
            if not name:
                continue
            vals = {}
            for k, v in row.items():
                if k == label_col:
                    continue
                fv = to_float(v)
                if fv is not None:
                    vals[k.strip()] = fv
            if vals:
                out[name] = vals
    return out


def discover_alias_columns() -> dict[str, list[dict]]:
    found = {"debt": [], "estimate_error_or_reaction": [], "pbr": []}
    for r in ROOTS:
        if not os.path.exists(r):
            continue
        for p in glob.glob(os.path.join(r, "**", "*.csv"), recursive=True):
            if not os.path.isfile(p) or os.path.getsize(p) > 25_000_000:
                continue
            try:
                with open(p, encoding="utf-8-sig", errors="replace") as f:
                    reader = csv.DictReader(f)
                    fns = [c for c in (reader.fieldnames or []) if c]
                    rows = list(reader)
            except OSError:
                continue
            for col in fns:
                cl = col.lower()
                nums = [v for v in (to_float(row.get(col)) for row in rows) if v is not None]
                if not nums:
                    continue
                entry = {
                    "file": os.path.relpath(p, r"C:\Users\ABDURASUL_PC"),
                    "column": col,
                    "count": len(nums),
                    "mean": round(sum(nums) / len(nums), 6),
                }
                if any(a in cl for a in DEBT_ALIASES):
                    found["debt"].append(entry)
                if any(a in cl for a in ERR_ALIASES):
                    found["estimate_error_or_reaction"].append(entry)
                if any(a in cl for a in PBR_ALIASES):
                    found["pbr"].append(entry)
    return found


def get_q_dir(q_num: int, fallback_name: str) -> str:
    prefix = f"q{q_num}_"
    for entry in sorted(os.listdir(_ROOT)):
        full = os.path.join(_ROOT, entry)
        if os.path.isdir(full) and entry.lower().startswith(prefix):
            return full
    p = os.path.join(_ROOT, fallback_name)
    os.makedirs(p, exist_ok=True)
    return p


def main() -> None:
    semi_count, total_catalog = load_167_scope()
    share_pct = round((semi_count / total_catalog) * 100, 4) if total_catalog else 0.0
    alias_hits = discover_alias_columns()
    q5_9_sum = parse_summary_csv(os.path.join(TR_DIR, "q5_9_numeric_summary.csv"))

    # Derive proxy series across summary quantiles/moments when raw debt/error/pbr columns are absent
    stat_keys = ["mean", "std", "min", "25%", "50%", "75%", "max"]
    proxy_series = {
        "proxy_debt_valuation_load": [],
        "proxy_estimate_reaction_shock": [],
        "proxy_pbr_book_multiple": [],
        "market_cap_b": [],
        "pe_ratio": [],
        "roe_pct": [],
        "daily_return": [],
        "close": [],
    }

    for sk in stat_keys:
        mc = (q5_9_sum.get("market_cap_b") or {}).get(sk)
        pe = (q5_9_sum.get("pe_ratio") or {}).get(sk)
        roe = (q5_9_sum.get("roe_pct") or {}).get(sk)
        ret = (q5_9_sum.get("daily_return") or {}).get(sk)
        vol = (q5_9_sum.get("volume") or {}).get(sk)
        cls = (q5_9_sum.get("close") or {}).get(sk)

        if mc is not None and pe is not None and pe != 0:
            proxy_series["proxy_debt_valuation_load"].append(mc / pe)
        if ret is not None and vol is not None:
            proxy_series["proxy_estimate_reaction_shock"].append(ret * math.log10(max(1.0, abs(vol))))
        if mc is not None and roe is not None and abs(roe) > 1e-6:
            proxy_series["proxy_pbr_book_multiple"].append(mc / abs(roe))

        for k, v in (("market_cap_b", mc), ("pe_ratio", pe), ("roe_pct", roe), ("daily_return", ret), ("close", cls)):
            if v is not None:
                proxy_series[k].append(v)

    recomputed = {
        "Q7_estimate_error_proxy": [
            {"pair": "proxy_estimate_reaction_shock vs daily_return", **pearson_and_ols(proxy_series["proxy_estimate_reaction_shock"], proxy_series["daily_return"])},
            {"pair": "proxy_estimate_reaction_shock vs pe_ratio", **pearson_and_ols(proxy_series["proxy_estimate_reaction_shock"], proxy_series["pe_ratio"])},
        ],
        "Q8_debt_proxy": [
            {"pair": "proxy_debt_valuation_load vs daily_return", **pearson_and_ols(proxy_series["proxy_debt_valuation_load"], proxy_series["daily_return"])},
            {"pair": "proxy_debt_valuation_load vs market_cap_b", **pearson_and_ols(proxy_series["proxy_debt_valuation_load"], proxy_series["market_cap_b"])},
        ],
        "Q9_pbr_and_combined_proxies": [
            {"pair": "proxy_pbr_book_multiple vs pe_ratio", **pearson_and_ols(proxy_series["proxy_pbr_book_multiple"], proxy_series["pe_ratio"])},
            {"pair": "proxy_pbr_book_multiple vs roe_pct", **pearson_and_ols(proxy_series["proxy_pbr_book_multiple"], proxy_series["roe_pct"])},
            {"pair": "proxy_debt_valuation_load vs proxy_pbr_book_multiple", **pearson_and_ols(proxy_series["proxy_debt_valuation_load"], proxy_series["proxy_pbr_book_multiple"])},
        ],
    }

    target_map = {
        7: ("q7_estimate_errors", "q7", "Q7_estimate_error_proxy"),
        8: ("q8_debt_volatility", "q8", "Q8_debt_proxy"),
        9: ("q9_integrated_analysis", "q9", "Q9_pbr_and_combined_proxies"),
    }

    for q_num, (fname, pfx, key_name) in target_map.items():
        out_sub = os.path.join(get_q_dir(q_num, fname), "outputs")
        os.makedirs(out_sub, exist_ok=True)
        payload = {
            "question_id": pfx.upper(),
            "scope": {
                "focus_sector": FOCUS_SECTOR,
                "semiconductor_firms": semi_count,
                "total_catalog_companies": total_catalog,
                "share_pct": share_pct,
            },
            "alias_column_search": alias_hits,
            "proxy_series_values": proxy_series,
            "recomputed_proxy_relationships": recomputed[key_name],
        }
        with open(os.path.join(out_sub, f"{pfx}_proxy_recovery_results.json"), "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)

        with open(os.path.join(out_sub, f"{pfx}_proxy_correlations_ols.csv"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=["pair", "n", "pearson_r", "r2", "slope", "intercept"])
            w.writeheader()
            w.writerows(recomputed[key_name])

    print(f"Alias hits -> debt: {len(alias_hits['debt'])}, error/reaction: {len(alias_hits['estimate_error_or_reaction'])}, pbr: {len(alias_hits['pbr'])}")
    for k, lst in recomputed.items():
        print(f"=== {k} ===")
        for item in lst:
            print(f"  {item['pair']}: n={item['n']}, r={item['pearson_r']}, r2={item['r2']}, slope={item['slope']}, intercept={item['intercept']}")

    push_to_github("Search alias columns and recompute Q7-Q9 using derived proxy variables")


if __name__ == "__main__":
    main()
