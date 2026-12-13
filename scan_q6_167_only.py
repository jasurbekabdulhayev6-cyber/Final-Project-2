import csv
import glob
import json
import os
import shutil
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


def cleanup_q7_root_script() -> None:
    q7_dir = os.path.join(_ROOT, "q7_estimate_errors")
    os.makedirs(q7_dir, exist_ok=True)
    src_q7 = os.path.join(_ROOT, "complete_q7_final.py")
    if os.path.exists(src_q7):
        dst_q7 = os.path.join(q7_dir, "complete_q7_final.py")
        if os.path.exists(dst_q7):
            os.remove(dst_q7)
        shutil.move(src_q7, dst_q7)


def load_167_semiconductors() -> tuple[list[dict], int, set[str], set[str]]:
    ext_root = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub"
    comp_path = os.path.join(ext_root, "all_kompany_information_codes", "all_kompany_information_codes.csv")
    focus_sector = "Semiconductors and semiconductor equipment"

    companies = []
    total_catalog = 0
    codes = set()
    names = set()

    with open(comp_path, encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            total_catalog += 1
            sec_en = (row.get("sector_en") or "").strip()
            if focus_sector.lower() in sec_en.lower():
                item = dict(row)
                companies.append(item)
                for k in ("code_str", "code", "ticker", "stock_code"):
                    val = (item.get(k) or "").strip()
                    if val:
                        codes.add(val.lower())
                        codes.add(val.lstrip("0").lower())
                for k in ("name_en", "name", "company_name"):
                    val = (item.get(k) or "").strip()
                    if val:
                        names.add(val.lower())

    codes.discard("")
    names.discard("")
    return companies, total_catalog, codes, names


def scan_q6_for_167_companies(codes: set[str], names: set[str], exclude_dir: str) -> dict:
    q6_keywords = (
        "q6",
        "earnings_reaction",
        "reaction",
        "surprise",
        "event_study",
        "abnormal",
        "car",
        "return",
        "beat",
        "miss",
        "defect",
        "missing",
    )
    findings = {
        "matched_files_167": [],
        "total_matched_lines_167": 0,
        "q6_keyword_hits_167": [],
        "related_q6_files_in_repo": [],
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

            rel_p = os.path.relpath(abs_p, r"C:\Users\ABDURASUL_PC")
            low_p = abs_p.lower()
            size = os.path.getsize(abs_p)

            if any(tok in low_p for tok in ("q6", "earnings_reaction", "reaction", "surprise")):
                findings["related_q6_files_in_repo"].append({
                    "file": rel_p,
                    "size_bytes": size,
                })

            if not low_p.endswith((".csv", ".json", ".txt", ".md", ".log", ".py")):
                continue
            if size > 25_000_000:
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
                            if any(qk in low_line for qk in q6_keywords):
                                if len(findings["q6_keyword_hits_167"]) < 120:
                                    findings["q6_keyword_hits_167"].append({
                                        "file": rel_p,
                                        "line": idx,
                                        "preview": line.strip()[:220],
                                    })
            except OSError:
                continue

            if file_hits:
                findings["total_matched_lines_167"] += len(file_hits)
                findings["matched_files_167"].append({
                    "file": rel_p,
                    "match_count": len(file_hits),
                    "sample_matches": file_hits[:10],
                })

    findings["matched_files_167"].sort(key=lambda x: x["match_count"], reverse=True)
    return findings


def main() -> None:
    cleanup_q7_root_script()

    q6_dir = os.path.join(_ROOT, "q6_earnings_reaction")
    outdir = os.path.join(q6_dir, "outputs")
    os.makedirs(outdir, exist_ok=True)

    companies, total_catalog, codes, names = load_167_semiconductors()
    scan_data = scan_q6_for_167_companies(codes, names, outdir)

    search_out = {
        "scope_companies_count": len(companies),
        "total_catalog_companies": total_catalog,
        "matched_files_count": len(scan_data["matched_files_167"]),
        "total_matched_lines": scan_data["total_matched_lines_167"],
        "q6_keyword_hits_count": len(scan_data["q6_keyword_hits_167"]),
        "related_q6_files_count": len(scan_data["related_q6_files_in_repo"]),
        "scan_data": scan_data,
    }
    search_json_path = os.path.join(outdir, "q6_167_company_search.json")
    with open(search_json_path, "w", encoding="utf-8") as f:
        json.dump(search_out, f, indent=2, ensure_ascii=False)

    print(f"Scanned Q6 for {len(companies)} semiconductor companies.")
    print(f"Matched files: {len(scan_data['matched_files_167'])}, total matched lines: {scan_data['total_matched_lines_167']}")
    print(f"Q6 keyword hits among 167 companies: {len(scan_data['q6_keyword_hits_167'])}")
    print(f"Related Q6 files in repositories: {len(scan_data['related_q6_files_in_repo'])}")
    print(f"Saved Q6 167-company scan to: {search_json_path}")

    push_to_github("Search repository data for Q6 specifically across the 167 semiconductor companies")


if __name__ == "__main__":
    main()
