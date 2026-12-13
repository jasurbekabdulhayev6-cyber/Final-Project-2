import json
import os

targets = [
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q1_q4_unified_results.json",
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\q1_q4_unified_report.txt",
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT\yakuniy_1_4_hisobot.txt",
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\JASURBEK\04_pipeline_and_data\run_q3_and_all_charts_en.py",
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\JASURBEK\04_pipeline_and_data\run_q3_clean_en.py",
    r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\scripts\run_full_pipeline.py",
]

terms = ["q3", "sharp", "ordinary", "early", "late", "correl", "semiconductor", "increase", "decrease"]

for p in targets:
    print("=" * 72)
    print("FILE:", p)
    if not os.path.exists(p):
        print("  -> Mavjud emas")
        continue
    if p.lower().endswith(".json"):
        try:
            data = json.load(open(p, encoding="utf-8", errors="replace"))
            txt = json.dumps(data, indent=2, ensure_ascii=False)
        except Exception as e:
            print("  -> JSON o'qishda xato:", e)
            continue
    else:
        txt = open(p, encoding="utf-8", errors="replace").read()

    lines = txt.splitlines()
    hits = []
    for i, line in enumerate(lines):
        low = line.lower()
        if any(t in low for t in terms):
            start = max(0, i - 1)
            end = min(len(lines), i + 4)
            hits.append((i + 1, "\n".join(lines[start:end])))

    print(f"  Mos satr bloklari: {len(hits)}")
    for lineno, block in hits[:12]:
        print(f"  --- line {lineno} ---")
        for bl in block.splitlines():
            print("   ", bl[:160])
