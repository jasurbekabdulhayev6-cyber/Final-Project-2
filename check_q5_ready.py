import csv
import glob
import os

_ROOT = os.path.abspath(os.path.dirname(__file__))
for tmp in ["organize_q3_q4_scripts.py", "inspect_q5_q9_titles.py"]:
    p = os.path.join(_ROOT, tmp)
    if os.path.exists(p):
        os.remove(p)

roots = [
    r"C:\Users\ABDURASUL_PC\Final-Project-2",
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    r"C:\Users\ABDURASUL_PC\Final-Project",
]

print("=== Q5 / OPERATING MARGIN / EARNINGS FAYLLARI ===")
for root in roots:
    if not os.path.exists(root):
        continue
    for p in glob.glob(os.path.join(root, "**", "*"), recursive=True):
        if not os.path.isfile(p):
            continue
        rel = os.path.relpath(p, root)
        if ".git\\" in rel.lower():
            continue
        low = rel.lower()
        sz = os.path.getsize(p)
        if any(k in low for k in ["q5", "savol5", "margin", "operating", "earning", "financial", "fin_"]):
            cols = ""
            if low.endswith(".csv") and sz < 20_000_000:
                try:
                    with open(p, encoding="utf-8-sig", errors="replace") as f:
                        cols = f" | cols: {next(csv.reader(f), [])[:12]}"
                except Exception:
                    pass
            print(f"  [{os.path.basename(root)}] {rel} ({sz} B){cols}")
