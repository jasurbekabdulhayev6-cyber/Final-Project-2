import csv
import glob
import os

roots = [
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    r"C:\Users\ABDURASUL_PC\Final-Project-2",
]

candidates = []
for r in roots:
    if not os.path.exists(r):
        continue
    for p in glob.glob(os.path.join(r, "**", "*.csv"), recursive=True):
        if os.path.isfile(p):
            sz = os.path.getsize(p)
            if sz > 50_000:
                candidates.append((sz, p))

candidates.sort(reverse=True)
print(f"Topilgan yirik CSV fayllar ({len(candidates)} ta):")
for sz, p in candidates[:25]:
    try:
        with open(p, encoding="utf-8-sig", errors="replace") as f:
            reader = csv.reader(f)
            header = next(reader, [])
            sample = next(reader, [])
        print(f"  [{sz/1e6:.2f} MB] {p}")
        print(f"     cols: {header}")
        print(f"     row1: {sample[:8]}")
    except Exception as e:
        print(f"  [{sz/1e6:.2f} MB] {p} -> xato: {e}")
