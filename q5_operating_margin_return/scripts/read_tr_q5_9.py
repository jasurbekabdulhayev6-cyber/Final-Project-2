import csv
import json
import os

_ROOT = os.path.abspath(os.path.dirname(__file__))
TR_DIR = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT"


def main() -> None:
    targets = [
        "q5_9_empirical_results.json",
        "q5_9_results.json",
        "savol5_9_results.json",
        "q5_9_numeric_summary.csv",
    ]
    for name in targets:
        p = os.path.join(TR_DIR, name)
        print(f"=== {name} ===")
        if not os.path.exists(p):
            print("  [missing]")
            continue
        if name.endswith(".json"):
            with open(p, encoding="utf-8", errors="replace") as f:
                print(f.read()[:2500])
        elif name.endswith(".csv"):
            with open(p, encoding="utf-8-sig", errors="replace") as f:
                for idx, row in enumerate(csv.DictReader(f)):
                    if idx >= 25:
                        break
                    print(" ", row)


if __name__ == "__main__":
    main()
