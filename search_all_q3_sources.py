import glob
import os

roots = [
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    r"C:\Users\ABDURASUL_PC\Final-Project-2",
]

keywords = ["semiconductor", "sharp", "ordinary", "n_pairs", "early", "late", "daily_return", "correlation"]
found = []

for r in roots:
    if not os.path.exists(r):
        continue
    for p in glob.glob(os.path.join(r, "**", "*"), recursive=True):
        if not os.path.isfile(p):
            continue
        if p.lower().endswith((".txt", ".md", ".json", ".csv", ".py", ".svg")):
            sz = os.path.getsize(p)
            if sz > 15_000_000:
                continue
            try:
                txt = open(p, encoding="utf-8", errors="replace").read()
            except Exception:
                continue
            low = txt.lower()
            hits = [k for k in keywords if k in low]
            if hits:
                found.append((len(hits), sz, p, hits))

found.sort(key=lambda x: (-x[0], -x[1]))
print(f"Kalit so'zlar topilgan fayllar ({len(found)} ta):")
for h_cnt, sz, p, hits in found[:25]:
    print(f"  [{h_cnt} hits | {sz/1024:.1f} KB] {p}")
    print(f"     hits: {hits}")
