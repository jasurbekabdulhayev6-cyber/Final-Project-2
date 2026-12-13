import csv
import json
import os

# 1. Q2 fayllaridan Top-30 eslatmasini olib tashlash
q2_json = "q2_sector_return_gap/outputs/q2_complete_summary.json"
q2_md = "q2_sector_return_gap/outputs/Q2_DEFINITION_AND_REPORT.md"

if os.path.exists(q2_json):
    data = json.load(open(q2_json, encoding="utf-8"))
    if "compare" in data:
        data["compare"]["semiconductors_vs_market_context"] = (
            "Semiconductors and semiconductor equipment 167 ta kompaniya bilan bozorning yirik texnologik segmentini tashkil qiladi. "
            "Sektorlararo tafovutda esa eng yuqori va eng past daromadli sektorlar umumiy yoyilmaning asosiy qismini belgilaydi."
        )
    json.dump(data, open(q2_json, "w", encoding="utf-8"), indent=2, ensure_ascii=False)

if os.path.exists(q2_md):
    txt = open(q2_md, encoding="utf-8").read()
    txt = txt.replace("; Q1 Top-30 union n=4, mean abs move 11.5", "")
    open(q2_md, "w", encoding="utf-8").write(txt)

# 2. Butun kompaniyalar bazasi qaysi fayllarda borligini aniqlash
roots = [
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
    r"C:\Users\ABDURASUL_PC\stat-consulting-final",
    r"C:\Users\ABDURASUL_PC\Final-Project",
    r"C:\Users\ABDURASUL_PC\Final-Project-2",
]

found = []
for r in roots:
    if not os.path.exists(r):
        continue
    for cur, _, files in os.walk(r):
        for fn in files:
            full = os.path.join(cur, fn)
            if fn.lower().endswith(".csv"):
                try:
                    with open(full, encoding="utf-8-sig", errors="replace") as f:
                        rd = csv.DictReader(f)
                        cols = rd.fieldnames or []
                        n_rows = sum(1 for _ in rd)
                    found.append((n_rows, full, cols))
                except Exception as e:
                    found.append((-1, full, [str(e)]))
            elif fn.lower().endswith(".json"):
                found.append((0, full, ["JSON"]))

found.sort(reverse=True)
print("=== MAVJUD BARCHA MA'LUMOT FAYLLARI ===")
for n_rows, path, cols in found[:30]:
    print(f"rows={n_rows} | {path}")
    print(f"   ustunlar: {cols[:10]}")
