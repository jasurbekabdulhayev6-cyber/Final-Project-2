import glob
import os

_ROOT = os.path.abspath(os.path.dirname(__file__))
old_rb = os.path.join(_ROOT, "rebuild_q6_clean.py")
if os.path.exists(old_rb):
    os.remove(old_rb)

roots = [
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    r"C:\Users\ABDURASUL_PC\Final-Project-2",
]

for root in roots:
    if not os.path.exists(root):
        continue
    for p in glob.glob(os.path.join(root, "**", "*"), recursive=True):
        if not os.path.isfile(p) or ".git\\" in p.lower():
            continue
        if p.lower().endswith((".md", ".txt", ".json", ".csv")):
            txt = open(p, encoding="utf-8", errors="replace").read()
            lines = txt.splitlines()
            hits = []
            for i, l in enumerate(lines):
                low = l.lower()
                if any(k in low for k in ["beat", "miss", "q6_earnings_reaction", "earnings announcement reaction"]):
                    hits.append(f"L{i+1}: {l.strip()[:160]}")
            if hits:
                print(f"[{os.path.basename(p)}] ({p})")
                for h in hits[:12]:
                    print("  ", h)
