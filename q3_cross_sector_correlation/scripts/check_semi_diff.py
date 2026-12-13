import csv

comp = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\all_kompany_information_codes\all_kompany_information_codes.csv"

with open(comp, encoding="utf-8-sig", errors="replace") as f:
    reader = csv.DictReader(f)
    cols = reader.fieldnames or []
    col_counts = {c: 0 for c in cols}
    any_row_count = 0
    total_rows = 0

    for row in reader:
        total_rows += 1
        row_hit = False
        for c in cols:
            val = str(row.get(c) or "").lower()
            if "semiconductor" in val:
                col_counts[c] += 1
                row_hit = True
        if row_hit:
            any_row_count += 1

print("Total rows:", total_rows)
print("Any column match (row count):", any_row_count)
print("Columns:", cols)
for c, cnt in col_counts.items():
    print(f"  - {c}: {cnt}")
