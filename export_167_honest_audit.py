import csv
import json
import math
import os
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

COMP_CSV = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\all_kompany_information_codes\all_kompany_information_codes.csv"
TR_DIR = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT"
FOCUS_SECTOR = "Semiconductors and semiconductor equipment"


def to_float(val: object) -> float | None:
    if val is None or isinstance(val, bool):
        return None
    s = str(val).strip().replace(",", "").replace("%", "")
    if not s or s.lower() in ("nan", "null", "none", "inf", "-inf", "na", "n/a"):
        return None
    try:
        x = float(s)
        return x if math.isfinite(x) else None
    except ValueError:
        return None


def main() -> None:
    semi_firms = []
    total_firms = 0
    if os.path.exists(COMP_CSV):
        with open(COMP_CSV, encoding="utf-8-sig", errors="replace") as f:
            for row in csv.DictReader(f):
                total_firms += 1
                if FOCUS_SECTOR.lower() in (row.get("sector_en") or "").strip().lower():
                    semi_firms.append({
                        "code_str": (row.get("code_str") or "").strip(),
                        "name": (row.get("name") or "").strip(),
                        "name_en": (row.get("name_en") or "").strip(),
                        "sector_en": (row.get("sector_en") or "").strip(),
                        "market_en": (row.get("market_en") or "").strip(),
                    })

    q5_9_rows = []
    q5_9_path = os.path.join(TR_DIR, "q5_9_numeric_summary.csv")
    if os.path.exists(q5_9_path):
        with open(q5_9_path, encoding="utf-8-sig", errors="replace") as f:
            reader = csv.DictReader(f)
            fns = reader.fieldnames or []
            lbl_col = fns[0] if fns else "metric"
            for r in reader:
                q5_9_rows.append({
                    "metric": (r.get(lbl_col) or "").strip(),
                    "count": to_float(r.get("count")),
                    "mean": to_float(r.get("mean")),
                    "std": to_float(r.get("std")),
                    "min": to_float(r.get("min")),
                    "p25": to_float(r.get("25%")),
                    "p50": to_float(r.get("50%")),
                    "p75": to_float(r.get("75%")),
                    "max": to_float(r.get("max")),
                })

    outdir = os.path.join(_ROOT, "q9_integrated_analysis", "outputs")
    os.makedirs(outdir, exist_ok=True)

    master_167_path = os.path.join(outdir, "q9_167_semiconductors_master.csv")
    with open(master_167_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["code_str", "name", "name_en", "sector_en", "market_en"])
        w.writeheader()
        w.writerows(semi_firms)

    audit_obj = {
        "semiconductor_firms_count": len(semi_firms),
        "total_catalog_firms": total_firms,
        "share_pct": round((len(semi_firms) / total_firms) * 100, 4) if total_firms else 0.0,
        "firm_level_numeric_panel_available": False,
        "reason": "Local files contain the 167 semiconductor company records and summary/sample tables, without a 167-row raw time-series/fundamental panel file.",
        "q5_9_summary_table": q5_9_rows,
    }

    with open(os.path.join(outdir, "q9_167_honest_data_audit.json"), "w", encoding="utf-8") as f:
        json.dump(audit_obj, f, indent=2, ensure_ascii=False)

    print(f"Exported {len(semi_firms)} semiconductor firms to q9_167_semiconductors_master.csv (out of {total_firms})")
    for item in q5_9_rows:
        print(f"  {item['metric']}: count={item['count']}, mean={item['mean']}, std={item['std']}, median={item['p50']}")

    push_to_github("Export 167 semiconductor firms master list and honest data audit")


if __name__ == "__main__":
    main()
