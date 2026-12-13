import glob
import os

target = r"C:\Users\ABDURASUL_PC\Final-Project"

if not os.path.exists(target):
    print("Papkasi topilmadi:", target)
else:
    matches = []
    for p in glob.glob(os.path.join(target, "**", "*"), recursive=True):
        if not os.path.isfile(p) or ".git\\" in p.lower():
            continue
        rel = os.path.relpath(p, target)
        low = rel.lower()
        if any(k in low for k in ["q6", "savol6", "savol_6", "earning", "reaction", "event"]):
            matches.append((rel, os.path.getsize(p), p))

    print(f"Final-Project ichida topilgan Q6/earnings fayllar ({len(matches)} ta):")
    for rel, sz, p in matches:
        print(f"  - {rel} ({sz} B)")
        if p.lower().endswith((".md", ".txt", ".json", ".csv", ".py")) and sz < 2_000_000:
            lines = open(p, encoding="utf-8", errors="replace").read().splitlines()
            hits = [f"L{i+1}: {l.strip()[:150]}" for i, l in enumerate(lines) if any(w in l.lower() for w in ["q6", "savol 6", "6-savol", "beat", "miss", "-10", "+10", "earning"])]
            for h in hits[:8]:
                print("      ", h)
