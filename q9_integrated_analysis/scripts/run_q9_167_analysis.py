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
FOCUS_SECTOR = "Semiconductors and semiconductor equipment"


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


def load_167_firms() -> tuple[list[dict], int]:
    comp_path = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\all_kompany_information_codes\all_kompany_information_codes.csv"
    firms = []
    total = 0
    if os.path.exists(comp_path):
        with open(comp_path, encoding="utf-8-sig", errors="replace") as f:
            for row in csv.DictReader(f):
                total += 1
                sec = (row.get("sector_en") or "").strip().lower()
                if FOCUS_SECTOR.lower() in sec:
                    firms.append(dict(row))
    return firms, total


def main() -> None:
    q9_dir = os.path.join(_ROOT, "q9_integrated_analysis")
    outdir = os.path.join(q9_dir, "outputs")
    os.makedirs(outdir, exist_ok=True)
    excl = os.path.normcase(os.path.abspath(outdir))

    firms, total_catalog = load_167_firms()

    # 1. Parse q5_9_numeric_summary.csv for empirical summary statistics & pairwise OLS
    summary_csv = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q5_9_numeric_summary.csv"
    summary_metrics = {}
    if os.path.exists(summary_csv):
        with open(summary_csv, encoding="utf-8-sig", errors="replace") as f:
            reader = csv.DictReader(f)
            fns = reader.fieldnames or []
            label_col = fns[0] if fns else ""
            for row in reader:
                m_name = (row.get(label_col) or "").strip()
                if not m_name:
                    continue
                vals = {}
                for k, v in row.items():
                    if k == label_col:
                        continue
                    fv = to_float(v)
                    if fv is not None:
                        vals[k.strip()] = fv
                if vals:
                    summary_metrics[m_name] = vals

    stat_keys = ["mean", "std", "min", "25%", "50%", "75%", "max"]
    m_names = list(summary_metrics.keys())
    stat_pairs = []
    for i in range(len(m_names)):
        for j in range(i + 1, len(m_names)):
            m1, m2 = m_names[i], m_names[j]
            xs, ys = [], []
            for sk in stat_keys:
                v1 = summary_metrics[m1].get(sk)
                v2 = summary_metrics[m2].get(sk)
                if v1 is not None and v2 is not None:
                    xs.append(v1)
                    ys.append(v2)
            stat_pairs.append({"pair": f"{m1} vs {m2}", **pearson_and_ols(xs, ys)})

    # 2. Scan all CSV files for row-level numeric columns and compute pairwise correlations/OLS
    csv_pair_analyses = []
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

            num_cols = [c for c in fns if sum(1 for row in rows if to_float(row.get(c)) is not None) >= 3]
            if len(num_cols) < 2:
                continue

            pairs = []
            for i in range(len(num_cols)):
                for j in range(i + 1, len(num_cols)):
                    c1, c2 = num_cols[i], num_cols[j]
                    xs, ys = [], []
                    for row in rows:
                        v1 = to_float(row.get(c1))
                        v2 = to_float(row.get(c2))
                        if v1 is not None and v2 is not None:
                            xs.append(v1)
                            ys.append(v2)
                    st = pearson_and_ols(xs, ys)
                    if st["n"] >= 3 and st["pearson_r"] is not None:
                        pairs.append({"pair": f"{c1} vs {c2}", **st})

            if pairs:
                csv_pair_analyses.append({
                    "file": os.path.relpath(p, r"C:\Users\ABDURASUL_PC"),
                    "total_rows": len(rows),
                    "numeric_columns": num_cols,
                    "pairwise_results": pairs,
                })

    # 3. Aggregate numeric fields present inside the 167 semiconductor firm records
    firm_num_summary = {}
    if firms:
        all_keys = sorted({k for r in firms for k in r.keys()})
        for k in all_keys:
            vals = [v for v in (to_float(r.get(k)) for r in firms) if v is not None]
            if len(vals) >= 3:
                firm_num_summary[k] = {
                    "count": len(vals),
                    "mean": round(sum(vals) / len(vals), 6),
                    "min": round(min(vals), 6),
                    "max": round(max(vals), 6),
                }

    final_output = {
        "universe": {
            "focus_sector": FOCUS_SECTOR,
            "semiconductor_firms_count": len(firms),
            "total_catalog_companies": total_catalog,
            "share_pct": round((len(firms) / total_catalog) * 100, 4) if total_catalog else None,
        },
        "semiconductor_firm_numeric_fields": firm_num_summary,
        "q5_9_summary_metrics": summary_metrics,
        "q5_9_summary_stat_pairwise_ols": stat_pairs,
        "csv_row_level_pairwise_ols": csv_pair_analyses,
    }

    out_json = os.path.join(outdir, "q9_167_empirical_computed.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(final_output, f, indent=2, ensure_ascii=False)

    print(f"Semiconductor firms: {len(firms)} / {total_catalog}")
    print(f"Numeric fields inside 167 firms table: {list(firm_num_summary.keys())}")
    print(f"Parsed q5_9 summary metrics: {list(summary_metrics.keys())}")
    for sp in stat_pairs:
        if sp["pearson_r"] is not None:
            print(f"  [Q5_9 stat] {sp['pair']}: n={sp['n']}, r={sp['pearson_r']}, r2={sp['r2']}, slope={sp['slope']}, intercept={sp['intercept']}")
    for cp in csv_pair_analyses:
        print(f"  [CSV] {cp['file']} (rows={cp['total_rows']}):")
        for pr in cp["pairwise_results"][:8]:
            print(f"    - {pr['pair']}: n={pr['n']}, r={pr['pearson_r']}, r2={pr['r2']}, slope={pr['slope']}, intercept={pr['intercept']}")

    push_to_github("Compute empirical correlations and OLS for 167 semiconductor scope and available data")


if __name__ == "__main__":
    main()
