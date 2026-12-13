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


def load_167_firms() -> list[dict]:
    firms = []
    if not os.path.exists(COMP_CSV):
        return firms
    with open(COMP_CSV, encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            sec = (row.get("sector_en") or "").strip().lower()
            if FOCUS_SECTOR.lower() in sec:
                rec = dict(row)
                raw_c = rec.get("code_str") or rec.get("code") or rec.get("ticker") or rec.get("stock_code") or ""
                rec["_norm_code"] = norm_code(raw_c)
                firms.append(rec)
    return firms


def main() -> None:
    firms = load_167_firms()
    n_firms = len(firms)
    code_set = {r["_norm_code"] for r in firms if r["_norm_code"]}

    outdir = os.path.join(_ROOT, "q9_integrated_analysis", "outputs")
    os.makedirs(outdir, exist_ok=True)
    excl = os.path.normcase(os.path.abspath(outdir))

    # Map normalized company code -> dict of numeric metrics discovered across CSVs
    firm_metrics: dict[str, dict[str, float]] = {c: {} for c in code_set}
    matched_csv_sources = []

    code_cols_hints = ("code", "ticker", "stock_code", "종목코드", "단축코드", "symbol")

    for r in ROOTS:
        if not os.path.exists(r):
            continue
        for p in glob.glob(os.path.join(r, "**", "*.csv"), recursive=True):
            if not os.path.isfile(p) or os.path.normcase(os.path.abspath(p)).startswith(excl):
                continue
            if os.path.getsize(p) > 25_000_000:
                continue
            try:
                with open(p, encoding="utf-8-sig", errors="replace") as f:
                    reader = csv.DictReader(f)
                    fns = [c for c in (reader.fieldnames or []) if c]
                    rows = list(reader)
            except OSError:
                continue

            c_col = next((c for c in fns if any(h in c.lower() for h in code_cols_hints)), None)
            if not c_col:
                continue

            num_cols = [c for c in fns if c != c_col and sum(1 for row in rows if to_float(row.get(c)) is not None) >= 5]
            if not num_cols:
                continue

            hits_in_file = 0
            for row in rows:
                nc = norm_code(row.get(c_col))
                if nc in code_set:
                    hits_in_file += 1
                    for col in num_cols:
                        fv = to_float(row.get(col))
                        if fv is not None and col not in firm_metrics[nc]:
                            firm_metrics[nc][col] = fv
            if hits_in_file > 0:
                matched_csv_sources.append({
                    "file": os.path.relpath(p, r"C:\Users\ABDURASUL_PC"),
                    "code_col": c_col,
                    "matched_semi_rows": hits_in_file,
                    "numeric_cols": num_cols,
                })

    # Count coverage across the 167 semiconductor firms
    all_metric_names = sorted({k for m in firm_metrics.values() for k in m.keys()})
    coverage = {}
    for m_name in all_metric_names:
        vals = [firm_metrics[c][m_name] for c in code_set if m_name in firm_metrics[c]]
        coverage[m_name] = {
            "n_167_matched": len(vals),
            "full_167_ready": len(vals) == 167,
            "mean": round(sum(vals) / len(vals), 6) if vals else None,
            "min": round(min(vals), 6) if vals else None,
            "max": round(max(vals), 6) if vals else None,
        }

    full_167_cols = [k for k, v in coverage.items() if v["full_167_ready"]]
    pairs_167 = []
    for i in range(len(full_167_cols)):
        for j in range(i + 1, len(full_167_cols)):
            c1, c2 = full_167_cols[i], full_167_cols[j]
            xs, ys = [], []
            for c in code_set:
                if c1 in firm_metrics[c] and c2 in firm_metrics[c]:
                    xs.append(firm_metrics[c][c1])
                    ys.append(firm_metrics[c][c2])
            pairs_167.append({"pair": f"{c1} vs {c2}", **pearson_and_ols(xs, ys)})

    result_obj = {
        "target_semiconductor_firms": n_firms,
        "unique_normalized_codes": len(code_set),
        "matched_csv_sources_count": len(matched_csv_sources),
        "matched_csv_sources": matched_csv_sources,
        "metric_coverage_out_of_167": coverage,
        "full_167_ready_columns": full_167_cols,
        "full_167_pairwise_ols": pairs_167,
    }

    out_json = os.path.join(outdir, "q9_strict_167_firm_coverage_and_ols.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(result_obj, f, indent=2, ensure_ascii=False)

    print(f"Semiconductor firms loaded: {n_firms} (unique codes: {len(code_set)})")
    print(f"CSV files with company code matches: {len(matched_csv_sources)}")
    for ms in matched_csv_sources[:10]:
        print(" ", ms["file"], "-> matched_rows:", ms["matched_semi_rows"], "cols:", ms["numeric_cols"][:6])
    print("Metric coverage out of 167:")
    for k, v in coverage.items():
        print(f"  {k}: n={v['n_167_matched']}/167 (full_167_ready={v['full_167_ready']})")
    print(f"Full N=167 pairwise regressions computed: {len(pairs_167)}")
    for pr in pairs_167[:15]:
        print(f"  [N={pr['n']}] {pr['pair']}: r={pr['pearson_r']}, r2={pr['r2']}, slope={pr['slope']}, intercept={pr['intercept']}")

    push_to_github("Audit strict N=167 semiconductor firm-level coverage and compute N=167 OLS")


if __name__ == "__main__":
    main()
