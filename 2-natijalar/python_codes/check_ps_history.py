import glob
import json
import os
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def main() -> None:
    q9_dir = os.path.join(_ROOT, "q9_integrated_analysis")
    outdir = os.path.join(q9_dir, "outputs")
    os.makedirs(outdir, exist_ok=True)

    # 1. Read PowerShell history if available
    hist_path = os.path.join(
        os.environ.get("APPDATA", ""),
        "Microsoft",
        "Windows",
        "PowerShell",
        "PSReadLine",
        "ConsoleHost_history.txt",
    )
    ps_lines = []
    if os.path.exists(hist_path):
        with open(hist_path, encoding="utf-8", errors="replace") as f:
            ps_lines = [line.rstrip("\r\n") for line in f if line.strip()]

    interesting_ps = [
        l for l in ps_lines
        if any(k in l.lower() for k in ("q9", "q5", "solve", "finalize", "recalc", "audit", "scan", "complete", "167", "debt", "pbr", "surprise", "vol"))
    ]

    # 2. Check existing .py files in Final-Project-2 and Final-Project-GitHub for Q9 logic
    script_roots = [_ROOT, r"C:\Users\ABDURASUL_PC\Final-Project-GitHub"]
    matched_scripts = []
    for sr in script_roots:
        if not os.path.exists(sr):
            continue
        for p in glob.glob(os.path.join(sr, "**", "*.py"), recursive=True):
            low = p.lower()
            if any(k in low for k in ("q9", "q5_q9", "q1_q9", "solve_", "finalize_", "recalc_", "complete_")):
                try:
                    with open(p, encoding="utf-8", errors="replace") as f:
                        txt = f.read()
                    matched_scripts.append({
                        "file": os.path.relpath(p, r"C:\Users\ABDURASUL_PC"),
                        "lines": len(txt.splitlines()),
                        "has_pearson": "pearson" in txt.lower() or "corrcoef" in txt.lower() or "corr(" in txt.lower(),
                        "has_ols": "ols" in txt.lower() or "linregress" in txt.lower() or "polyfit" in txt.lower() or "slope" in txt.lower(),
                        "has_167": "167" in txt,
                    })
                except OSError:
                    continue

    out_obj = {
        "ps_history_path": hist_path,
        "ps_history_exists": os.path.exists(hist_path),
        "total_ps_history_lines": len(ps_lines),
        "matched_ps_history_lines": interesting_ps[-60:],
        "matched_calculation_scripts": matched_scripts,
    }
    out_path = os.path.join(outdir, "ps_history_and_scripts_check.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out_obj, f, indent=2, ensure_ascii=False)

    print(f"PS history exists: {os.path.exists(hist_path)}, total lines: {len(ps_lines)}, matched lines: {len(interesting_ps)}")
    for line in interesting_ps[-25:]:
        print("  PS>", line[:140])
    print(f"Matched calculation scripts: {len(matched_scripts)}")
    for sc in matched_scripts[:25]:
        print(f"  PY> {sc['file']} (lines={sc['lines']}, pearson={sc['has_pearson']}, ols={sc['has_ols']}, has_167={sc['has_167']})")

    push_to_github("Inspect PowerShell history and existing Q9 calculation scripts")


if __name__ == "__main__":
    main()
