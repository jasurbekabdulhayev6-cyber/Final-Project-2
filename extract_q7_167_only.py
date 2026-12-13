import csv
import glob
import json
import os
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

REPO_ROOTS = [
    r"C:\Users\ABDURASUL_PC\Final-Project",
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    _ROOT,
]


def load_167_companies(csv_path: str) -> tuple[list[dict], set[str], set[str]]:
    companies = []
    codes = set()
    names = set()
    with open(csv_path, encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            companies.append(dict(row))
            for k in ("code_str", "code", "ticker", "stock_code"):
                val = (row.get(k) or "").strip()
                if val:
                    codes.add(val.lower())
                    codes.add(val.lstrip("0").lower())
            for k in ("name_en", "name", "company_name"):
                val = (row.get(k) or "").strip()
                if val:
                    names.add(val.lower())
    codes.discard("")
    names.discard("")
    return companies, codes, names


def scan_for_167_companies(codes: set[str], names: set[str], exclude_dir: str) -> dict:
    findings = {
        "matched_files": [],
        "total_matched_lines": 0,
        "estimate_or_error_column_hits": [],
    }
    norm_exclude = os.path.normcase(os.path.abspath(exclude_dir))

    for root in REPO_ROOTS:
        if not os.path.exists(root):
            continue
        for path in sorted(glob.glob(os.path.join(root, "**", "*"), recursive=True)):
            if not os.path.isfile(path):
                continue
            abs_p = os.path.abspath(path)
            if os.path.normcase(abs_p).startswith(norm_exclude):
                continue
            if "\\.git\\" in os.path.normcase(abs_p):
                continue

            low_p = abs_p.lower()
            if not low_p.endswith((".csv", ".json", ".txt", ".md", ".log")):
                continue
            if os.path.getsize(abs_p) > 25_000_000:
                continue

            file_hits = []
            try:
                with open(abs_p, encoding="utf-8", errors="replace") as f:
                    for idx, line in enumerate(f, 1):
                        low_line = line.lower()
                        code_match = any(c in low_line for c in codes)
                        name_match = any(n in low_line for n in names)
                        if code_match or name_match:
                            file_hits.append({
                                "line": idx,
                                "code_match": code_match,
                                "name_match": name_match,
                                "preview": line.strip()[:220],
                            })
                            if any(tok in low_line for tok in ("estimate", "actual", "error", "revision", "beat", "miss")):
                                if len(findings["estimate_or_error_column_hits"]) < 100:
                                    findings["estimate_or_error_column_hits"].append({
                                        "file": abs_p,
                                        "line": idx,
                                        "preview": line.strip()[:220],
                                    })
            except OSError:
                continue

            if file_hits:
                findings["total_matched_lines"] += len(file_hits)
                findings["matched_files"].append({
                    "file": abs_p,
                    "match_count": len(file_hits),
                    "sample_matches": file_hits[:10],
                })

    return findings


def main() -> None:
    stale_script = os.path.join(_ROOT, "check_q7_history_and_repo.py")
    if os.path.exists(stale_script):
        os.remove(stale_script)

    outdir = os.path.join(_ROOT, "q7_estimate_errors", "outputs")
    os.makedirs(outdir, exist_ok=True)
    semi_csv = os.path.join(outdir, "q7_semiconductors_167.csv")

    companies, codes, names = load_167_companies(semi_csv)
    scan_results = scan_for_167_companies(codes, names, outdir)

    output_payload = {
        "scope_companies_count": len(companies),
        "matched_files_count": len(scan_results["matched_files"]),
        "total_matched_lines": scan_results["total_matched_lines"],
        "estimate_or_error_hits_count": len(scan_results["estimate_or_error_column_hits"]),
        "scan_results": scan_results,
    }

    out_json = os.path.join(outdir, "q7_167_company_search.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(output_payload, f, indent=2, ensure_ascii=False)

    print(f"Scanned for {len(companies)} semiconductor companies.")
    print(f"Matched files: {len(scan_results['matched_files'])}, total matched lines: {scan_results['total_matched_lines']}")
    print(f"Estimate/error keyword hits among 167 companies: {len(scan_results['estimate_or_error_column_hits'])}")
    print(f"Saved results to: {out_json}")

    push_to_github("Search repository data specifically for the 167 semiconductor companies in Q7")


if __name__ == "__main__":
    main()
