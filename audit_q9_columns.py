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

SCAN_ROOTS = [
    r"C:\Users\ABDURASUL_PC\Final-Project",
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    _ROOT,
]

ALL_METRIC_HINTS = (
    "debt", "lev", "부채", "레버리지", "차입", "자산", "자본",
    "err", "surp", "est", "react", "car", "bhar", "abret", "오차", "서프라이즈", "반응",
    "vol", "std", "sigma", "ret", "변동성", "수익률", "price", "close"
)


def is_num(val: object) -> bool:
    if val is None:
        return False
    s = str(val).strip().replace(",", "").replace("%", "")
    if not s or s.lower() in ("nan", "null", "none", "inf", "-inf", "na", "n/a"):
        return False
    try:
        return math.isfinite(float(s))
    except ValueError:
        return False


def main() -> None:
    q9_dir = os.path.join(_ROOT, "q9_integrated_analysis")
    outdir = os.path.join(q9_dir, "outputs")
    os.makedirs(outdir, exist_ok=True)

    scan_path = os.path.join(outdir, "q9_history_and_repo_scan.json")
    targets = set()
    if os.path.exists(scan_path):
        with open(scan_path, encoding="utf-8") as f:
            sdata = json.load(f)
        repo_scan = sdata.get("repository_scan") or {}
        for grp in ("matched_files_167_with_q9_terms", "related_q9_files"):
            for item in (repo_scan.get(grp) or []):
                rel = item.get("file")
                if rel:
                    targets.add(os.path.normpath(os.path.join(r"C:\Users\ABDURASUL_PC", rel)))

    for root in SCAN_ROOTS:
        if not os.path.exists(root):
            continue
        for p in glob.glob(os.path.join(root, "**", "*"), recursive=True):
            if os.path.isfile(p) and p.lower().endswith((".csv", ".json")) and os.path.getsize(p) < 30_000_000:
                targets.add(os.path.normpath(p))

    excl = os.path.normcase(os.path.abspath(outdir))
    csv_catalog = []

    for p in sorted(targets):
        if not os.path.isfile(p) or os.path.normcase(os.path.abspath(p)).startswith(excl):
            continue
        if not p.lower().endswith(".csv"):
            continue
        try:
            with open(p, encoding="utf-8-sig", errors="replace") as f:
                reader = csv.DictReader(f)
                fns = [c for c in (reader.fieldnames or []) if c]
                sample_rows = []
                for idx, r in enumerate(reader):
                    if idx >= 200:
                        break
                    sample_rows.append(r)
        except OSError:
            continue

        if not fns or not sample_rows:
            continue

        numeric_cols = []
        for col in fns:
            cl = col.lower()
            num_cnt = sum(1 for r in sample_rows if is_num(r.get(col)))
            if num_cnt > 0 and any(h in cl for h in ALL_METRIC_HINTS):
                numeric_cols.append({"column": col, "numeric_in_first_200": num_cnt})

        if numeric_cols:
            csv_catalog.append({
                "file": os.path.relpath(p, r"C:\Users\ABDURASUL_PC"),
                "sampled_rows": len(sample_rows),
                "all_columns": fns,
                "candidate_numeric_columns": numeric_cols,
            })

    diag_path = os.path.join(outdir, "q9_available_columns_audit.json")
    with open(diag_path, "w", encoding="utf-8") as f:
        json.dump(csv_catalog, f, indent=2, ensure_ascii=False)

    print(f"CSV files with candidate numeric metric columns: {len(csv_catalog)}")
    for item in csv_catalog[:20]:
        cols_str = ", ".join(f"{x['column']}({x['numeric_in_first_200']})" for x in item["candidate_numeric_columns"])
        print(f" - {item['file']} -> {cols_str}")
    print(f"Saved full audit to: {diag_path}")
    push_to_github("Audit all available CSV numeric metric columns for Q9")


if __name__ == "__main__":
    main()
