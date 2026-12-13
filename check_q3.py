import csv
import os

rep = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q1_q4_unified_report.txt"
corr = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q7_correlation_matrix.csv"
comp = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\all_kompany_information_codes\all_kompany_information_codes.csv"

print("=== Q3 REPORT LINES ===")
if os.path.exists(rep):
    with open(rep, encoding="utf-8", errors="replace") as f:
        for i, line in enumerate(f, 1):
            low = line.lower()
            if "q3" in line or "corr" in low or "sharp" in low or "ordinary" in low:
                print(f"{i}: {line.rstrip()}")
else:
    print("Report topilmadi:", rep)

print("\n=== q7_correlation_matrix.csv ===")
if os.path.exists(corr):
    with open(corr, encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            print(row)
else:
    print("Corr CSV topilmadi:", corr)

print("\n=== SEMICONDUCTORS COUNT ===")
if os.path.exists(comp):
    semi = 0
    total = 0
    with open(comp, encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            total += 1
            val = " ".join(str(v) for v in row.values() if v).lower()
            if "semiconductor" in val:
                semi += 1
    print(f"semi={semi}, total={total}")
else:
    print("Company CSV topilmadi:", comp)
