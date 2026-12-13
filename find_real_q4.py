import glob
import os
import shutil
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

# 1. Yaratilgan Q4 papka va skriptni o'chirish
q4_dir = os.path.join(_ROOT, "q4_volatility_and_sharp_moves")
if os.path.exists(q4_dir):
    shutil.rmtree(q4_dir)

build_q4 = os.path.join(_ROOT, "build_q4_report.py")
if os.path.exists(build_q4):
    os.remove(build_q4)

push_to_github("Remove invalid Q4 audit folder before locating real Q4 source")

# 2. Haqiqiy Q4 savoli va hisob-kitoblarini boshqa fayllardan qidirish
roots = [
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    r"C:\Users\ABDURASUL_PC\Final-Project-2",
]

print("\n=== HAQIQIY Q4 MANBALARINI QIDIRISH ===")
for r in roots:
    if not os.path.exists(r):
        continue
    for p in glob.glob(os.path.join(r, "**", "*"), recursive=True):
        if not os.path.isfile(p):
            continue
        if not p.lower().endswith((".txt", ".md", ".json", ".py", ".csv")):
            continue
        if os.path.getsize(p) > 8_000_000:
            continue
        try:
            txt = open(p, encoding="utf-8", errors="replace").read()
        except Exception:
            continue
        lines = txt.splitlines()
        matches = []
        for idx, line in enumerate(lines):
            low = line.lower()
            if ("q4" in low or "question 4" in low or "savol 4" in low) and "nan" not in low:
                snippet = " | ".join(l.strip() for l in lines[max(0, idx-1):min(len(lines), idx+4)] if l.strip())
                matches.append((idx + 1, snippet[:220]))
        if matches:
            print(f"\nFILE: {p} ({len(matches)} matches)")
            for ln, snip in matches[:6]:
                print(f"  L{ln}: {snip}")
