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

HISTORY_PATH = os.path.join(
    os.environ.get("APPDATA", ""),
    "Microsoft",
    "Windows",
    "PowerShell",
    "PSReadLine",
    "ConsoleHost_history.txt",
)

Q9_TERMS = (
    "q9",
    "q5_9",
    "savol5_9",
    "debt",
    "leverage",
    "estimate",
    "error",
    "reaction",
    "return",
    "volatility",
    "vol",
)


def cleanup_q8_root_script() -> None:
    q8_dir = os.path.join(_ROOT, "q8_debt_volatility")
    os.makedirs(q8_dir, exist_ok=True)
    for fname in ("complete_q8_final.py", "read_q8_conclusion.py"):
        src = os.path.join(_ROOT, fname)
        if os.path.exists(src):
            dst = os.path.join(q8_dir, fname)
            if os.path.exists(dst):
                os.remove(dst)
            shutil.move(src, dst)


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


def scan_powershell_history_q9() -> dict:
    result = {
        "history_exists": os.path.exists(HISTORY_PATH),
        "total_history_lines": 0,
        "matched_lines": [],
    }
    if not result["history_exists"]:
        return result

    with open(HISTORY_PATH, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()

    result["total_history_lines"] = len(lines)
    for idx, line in enumerate(lines, 1):
        low = line.lower()
        if any(k in low for k in Q9_TERMS):
            result["matched_lines"].append({
                "line_no": idx,
                "preview": line.strip()[:220],
            })
    result["matched_lines"] = result["matched_lines"][-80:]
    return result


def scan_repositories_q9(codes: set[str], names: set[str], exclude_dir: str) -> dict:
    findings = {
        "related_q9_files": [],
        "matched_files_q9_keywords": [],
        "total_q9_keyword_lines": 0,
        "matched_files_167_with_q9_terms": [],
        "total_167_q9_lines": 0,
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

            if any(tok in low_p for tok in ("q9", "q5_9", "savol5_9", "debt", "volatility")):
                findings["related_q9_files"].append({
                    "file": rel_p,
                    "size_bytes": size,
                })

            if not low_p.endswith((".csv", ".json", ".txt", ".md", ".log", ".py")):
                continue
            if size > 25_000_000:
                continue

            q9_hits = []
            firm167_q9_hits = []
            try:
                with open(abs_p, encoding="utf-8", errors="replace") as f:
                    for idx, line in enumerate(f, 1):
                        low_line = line.lower()
                        if any(k in low_line for k in Q9_TERMS):
                            q9_hits.append({
                                "line": idx,
                                "preview": line.strip()[:220],
                            })
                            if any(c in low_line for c in codes) or any(n in low_line for n in names):
                                firm167_q9_hits.append({
                                    "line": idx,
                                    "preview": line.strip()[:220],
                                })
            except OSError:
                continue

            if q9_hits:
                findings["total_q9_keyword_lines"] += len(q9_hits)
                findings["matched_files_q9_keywords"].append({
                    "file": rel_p,
                    "match_count": len(q9_hits),
                    "sample_matches": q9_hits[:10],
                })

            if firm167_q9_hits:
                findings["total_167_q9_lines"] += len(firm167_q9_hits)
                findings["matched_files_167_with_q9_terms"].append({
                    "file": rel_p,
                    "match_count": len(firm167_q9_hits),
                    "sample_matches": firm167_q9_hits[:10],
                })

    findings["matched_files_q9_keywords"].sort(key=lambda x: x["match_count"], reverse=True)
    findings["matched_files_167_with_q9_terms"].sort(key=lambda x: x["match_count"], reverse=True)
    return findings


def main() -> None:
    cleanup_q8_root_script()

    q9_dir = os.path.join(_ROOT, "q9_integrated_analysis")
    outdir = os.path.join(q9_dir, "outputs")
    os.makedirs(outdir, exist_ok=True)

    companies, total_catalog, codes, names = load_167_semiconductors()
    history_data = scan_powershell_history_q9()
    repo_data = scan_repositories_q9(codes, names, outdir)

    scan_payload = {
        "question_en": (
            "Among the 167 companies in the Semiconductors and semiconductor equipment sector (KOSPI), "
            "how do financial leverage/debt ratios, earnings estimate errors or announcement reactions, "
            "and return volatility relate to one another?"
        ),
        "scope_companies_count": len(companies),
        "total_catalog_companies": total_catalog,
        "powershell_history": history_data,
        "repository_scan": repo_data,
    }

    out_json = os.path.join(outdir, "q9_history_and_repo_scan.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(scan_payload, f, indent=2, ensure_ascii=False)

    print(f"PowerShell history Q9 matches: {len(history_data['matched_lines'])} (total lines: {history_data['total_history_lines']})")
    print(f"Related Q9/q5_9/debt/volatility files in repositories: {len(repo_data['related_q9_files'])}")
    print(f"Files with Q9 terms: {len(repo_data['matched_files_q9_keywords'])} (lines: {repo_data['total_q9_keyword_lines']})")
    print(f"Files with 167 semiconductor firms + Q9 terms: {len(repo_data['matched_files_167_with_q9_terms'])} (lines: {repo_data['total_167_q9_lines']})")
    print(f"Saved Q9 scan to: {out_json}")

    push_to_github("Scan PowerShell history and repositories for Q9 evidence across 167 semiconductor firms")


if __name__ == "__main__":
    main()
