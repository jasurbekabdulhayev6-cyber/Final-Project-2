import glob
import json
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


def main() -> None:
    q9_dir = os.path.join(_ROOT, "q9_integrated_analysis")
    outdir = os.path.join(q9_dir, "outputs")
    os.makedirs(outdir, exist_ok=True)

    by_root = {}
    q9_or_9_files = []

    for r in ROOTS:
        if not os.path.exists(r):
            by_root[r] = {"exists": False, "total_files": 0}
            continue
        files = [p for p in glob.glob(os.path.join(r, "**", "*"), recursive=True) if os.path.isfile(p)]
        by_root[r] = {"exists": True, "total_files": len(files)}
        for p in sorted(files):
            low = p.lower()
            if "q9" in low or "q_9" in low or "\\9" in low or "/9" in low or "9_" in os.path.basename(low):
                q9_or_9_files.append({
                    "rel": os.path.relpath(p, r"C:\Users\ABDURASUL_PC"),
                    "size": os.path.getsize(p),
                })

    out_path = os.path.join(outdir, "all_roots_q9_check.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({"roots": by_root, "matched_files": q9_or_9_files}, f, indent=2, ensure_ascii=False)

    print("Roots summary:", by_root)
    print(f"Matched q9/9-related files across all roots: {len(q9_or_9_files)}")
    for item in q9_or_9_files[:40]:
        print(f" - {item['rel']} ({item['size']} bytes)")

    push_to_github("Check all roots for Q9 and 9-related files")


if __name__ == "__main__":
    main()
