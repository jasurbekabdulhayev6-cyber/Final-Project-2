import csv
import glob
import os

ROOTS = [
    r"C:\Users\ABDURASUL_PC\Final-Project",
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    r"C:\Users\ABDURASUL_PC\Final-Project-2",
]

DATA_EXTS = (".csv", ".parquet", ".pkl", ".pickle", ".feather", ".db", ".sqlite", ".sqlite3", ".xlsx", ".xls", ".json", ".jsonl")

found_files = []
for r in ROOTS:
    if not os.path.exists(r):
        continue
    for p in glob.glob(os.path.join(r, "**", "*"), recursive=True):
        if not os.path.isfile(p):
            continue
        low = p.lower()
        if low.endswith(DATA_EXTS):
            sz_mb = os.path.getsize(p) / (1024 * 1024)
            found_files.append((sz_mb, os.path.relpath(p, r"C:\Users\ABDURASUL_PC"), p))

found_files.sort(reverse=True)
print(f"Total data files found across all roots: {len(found_files)}")
for sz_mb, rel, full_p in found_files[:30]:
    header_info = ""
    if full_p.lower().endswith(".csv"):
        try:
            with open(full_p, encoding="utf-8-sig", errors="replace") as f:
                first_line = f.readline().strip()
            header_info = f" | cols: {first_line[:90]}"
        except OSError:
            pass
    print(f"  [{sz_mb:7.2f} MB] {rel}{header_info}")
