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

MISSING_TARGET_HINTS = (
    "pbr", "pb_ratio", "price_to_book",
    "debt", "leverage", "lev", "부채", "레버리지", "차입",
    "estimate_error", "est_error", "surprise", "earnings_surprise", "reaction", "car", "bhar", "abret", "오차", "서프라이즈", "반응"
)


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


def pearson_and_ols(xs: list[float], ys: list[float]) -> dict:
    n = min(len(xs), len(ys))
    xs = xs[:n]
    ys = ys[:n]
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


def main() -> None:
    q9_dir = os.path.join(_ROOT, "q9_integrated_analysis")
    outdir = os.path.join(q9_dir, "outputs")
    os.makedirs(outdir, exist_ok=True)
    excl = os.path.normcase(os.path.abspath(outdir))

    target_matches = []
    for r in ROOTS:
        if not os.path.exists(r):
            continue
        for p in glob.glob(os.path.join(r, "**", "*"), recursive=True):
            if not os.path.isfile(p) or os.path.normcase(os.path.abspath(p)).startswith(excl):
                continue
            if os.path.getsize(p) > 25_000_000:
                continue
            low = p.lower()
            rel = os.path.relpath(p, r"C:\Users\ABDURASUL_PC")
            if low.endswith(".csv"):
                try:
                    with open(p, encoding="utf-8-sig", errors="replace") as f:
                        reader = csv.DictReader(f)
                        fns = [c for c in (reader.fieldnames or []) if c]
                        rows = list(reader)
                    matched_cols = []
                    for col in fns:
                        cl = col.lower()
                        if any(h in cl for h in MISSING_TARGET_HINTS):
                            nums = [v for v in (to_float(row.get(col)) for row in rows) if v is not None]
                            matched_cols.append({"column": col, "numeric_count": len(nums)})
                    if matched_cols:
                        target_matches.append({"file": rel, "format": "csv", "columns": matched_cols})
                except OSError:
                    continue
            elif low.endswith((".json", ".txt", ".md")):
                try:
                    with open(p, encoding="utf-8", errors="replace") as f:
                        txt = f.read()
                    tl = txt.lower()
                    hits = [h for h in MISSING_TARGET_HINTS if h in tl]
                    if hits:
                        target_matches.append({"file": rel, "format": os.path.splitext(low)[1], "text_hints": hits[:10]})
                except OSError:
                    continue

    # Fallback calculation on available summary metrics (e.g., q5_9_numeric_summary.csv)
    summary_csv = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q5_9_numeric_summary.csv"
    available_metrics = {}
    if os.path.exists(summary_csv):
        with open(summary_csv, encoding="utf-8-sig", errors="replace") as f:
            for row in csv.DictReader(f):
                metric = (row.get("metric") or row.get("column") or row.get("name") or "").strip()
                if not metric:
                    # Fallback if first column has metric name
                    first_k = next(iter(row.keys()), None)
                    metric = (row.get(first_k) or "").strip() if first_k else ""
                if metric:
                    available_metrics[metric] = {
                        k: to_float(v) for k, v in row.items() if to_float(v) is not None
                    }

    # Build paired series across metrics' summary statistics (mean, std, min, 25%, 50%, 75%, max)
    stat_keys = ["mean", "std", "min", "25%", "50%", "75%", "max"]
    metric_names = [m for m in ("close", "daily_return", "market_cap_b", "volume", "roe_pct", "pe_ratio") if m in available_metrics]
    fallback_pairs = []
    for i in range(len(metric_names)):
        for j in range(i + 1, len(metric_names)):
            m1, m2 = metric_names[i], metric_names[j]
            xs, ys = [], []
            for sk in stat_keys:
                v1 = available_metrics[m1].get(sk)
                v2 = available_metrics[m2].get(sk)
                if v1 is not None and v2 is not None:
                    xs.append(v1)
                    ys.append(v2)
            stats = pearson_and_ols(xs, ys)
            fallback_pairs.append({"pair": f"{m1} vs {m2}", "basis": "summary_quantiles_and_moments", **stats})

    result_obj = {
        "missing_target_search": {
            "searched_terms": list(MISSING_TARGET_HINTS),
            "matches_found": len(target_matches),
            "matches": target_matches[:50],
        },
        "available_metrics_found": available_metrics,
        "fallback_correlations_and_ols": fallback_pairs,
    }

    out_path = os.path.join(outdir, "q9_search_and_fallback_results.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result_obj, f, indent=2, ensure_ascii=False)

    print(f"Target matches (pbr/debt/estimate_error/reaction): {len(target_matches)}")
    for item in target_matches[:15]:
        print(" ", item)
    print(f"Available summary metrics: {list(available_metrics.keys())}")
    for fp in fallback_pairs:
        print(f"  {fp['pair']}: n={fp['n']}, r={fp['pearson_r']}, r2={fp['r2']}, slope={fp['slope']}, intercept={fp['intercept']}")

    push_to_github("Search missing Q9 metrics and compute fallback correlations/OLS")


if __name__ == "__main__":
    main()
