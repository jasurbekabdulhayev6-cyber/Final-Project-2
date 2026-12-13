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

FP_ROOT = r"C:\Users\ABDURASUL_PC\Final-Project"


def is_num(val: object) -> float | None:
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


def main() -> None:
    q9_dir = os.path.join(_ROOT, "q9_integrated_analysis")
    outdir = os.path.join(q9_dir, "outputs")
    os.makedirs(outdir, exist_ok=True)

    found_files = []
    if os.path.exists(FP_ROOT):
        for p in glob.glob(os.path.join(FP_ROOT, "**", "*"), recursive=True):
            if not os.path.isfile(p):
                continue
            low = p.lower()
            base = os.path.basename(low)
            if any(k in low for k in ("q9", "q_9", "question9", "question_9", "debt", "leverage", "volatility", "surprise", "reaction")):
                if low.endswith((".py", ".csv", ".json", ".md", ".txt", ".xlsx", ".xls", ".parquet", ".pkl", ".ipynb")):
                    found_files.append({
                        "path": p,
                        "rel": os.path.relpath(p, r"C:\Users\ABDURASUL_PC"),
                        "size": os.path.getsize(p),
                        "ext": os.path.splitext(low)[1],
                    })

    print(f"Found Q9/related files inside Final-Project: {len(found_files)}")
    for item in found_files[:40]:
        print(f" - [{item['ext']}] {item['rel']} ({item['size']} bytes)")

    # Inspect numeric CSV/JSON files found in Final-Project
    extracted_tables = []
    for item in found_files:
        p = item["path"]
        ext = item["ext"]
        if ext == ".csv" and item["size"] < 30_000_000:
            try:
                with open(p, encoding="utf-8-sig", errors="replace") as f:
                    reader = csv.DictReader(f)
                    fns = [c for c in (reader.fieldnames or []) if c]
                    rows = list(reader)
                num_cols = {}
                for col in fns:
                    vals = [v for v in (is_num(r.get(col)) for r in rows) if v is not None]
                    if vals:
                        num_cols[col] = {
                            "count": len(vals),
                            "mean": round(sum(vals) / len(vals), 6),
                            "min": round(min(vals), 6),
                            "max": round(max(vals), 6),
                        }
                if num_cols:
                    extracted_tables.append({
                        "file": item["rel"],
                        "total_rows": len(rows),
                        "columns": fns,
                        "numeric_summary": num_cols,
                    })
            except OSError:
                continue

        elif ext == ".json" and item["size"] < 30_000_000:
            try:
                with open(p, encoding="utf-8", errors="replace") as f:
                    data = json.load(f)
                extracted_tables.append({
                    "file": item["rel"],
                    "json_type": type(data).__name__,
                    "keys": list(data.keys())[:25] if isinstance(data, dict) else f"list_len={len(data)}",
                })
            except (OSError, ValueError):
                continue

    out_fp = os.path.join(outdir, "final_project_q9_discovery.json")
    with open(out_fp, "w", encoding="utf-8") as f:
        json.dump({
            "final_project_root": FP_ROOT,
            "found_files_count": len(found_files),
            "found_files": found_files,
            "extracted_tables": extracted_tables,
        }, f, indent=2, ensure_ascii=False)

    print(f"Numeric/JSON items inspected in Final-Project: {len(extracted_tables)}")
    for t in extracted_tables[:15]:
        if "numeric_summary" in t:
            cols_preview = ", ".join(f"{k}(n={v['count']}, mean={v['mean']})" for k, v in list(t["numeric_summary"].items())[:6])
            print(f" * CSV {t['file']}: rows={t['total_rows']} | {cols_preview}")
        else:
            print(f" * JSON {t['file']}: {t.get('keys')}")

    push_to_github("Discover Q9 calculation files and numeric tables in Final-Project")


if __name__ == "__main__":
    main()
