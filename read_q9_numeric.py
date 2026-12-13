import csv
import json
import os

_ROOT = os.path.abspath(os.path.dirname(__file__))
Q9_OUT = os.path.join(_ROOT, "q9_integrated_analysis", "outputs")


def load_json(path: str) -> dict:
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def print_q9_numeric_summary() -> None:
    summary = load_json(os.path.join(Q9_OUT, "q9_complete_summary.json"))
    csv_path = os.path.join(Q9_OUT, "q9_numeric_firm_table.csv")

    print("=== Q9 NUMERIC SUMMARY ===")
    print("Status:", summary.get("status", "unknown"))
    print("Scope:", f"{summary.get('companies_count', 167)} firms in {summary.get('focus_sector', 'Semiconductors and semiconductor equipment')}")

    num_ext = summary.get("numeric_extraction") or {}
    print(
        "Extracted Numeric Counts:",
        f"observations={num_ext.get('total_numeric_observations', 0)}, "
        f"files={num_ext.get('source_files_with_numeric_rows', 0)}, "
        f"firms_with_metrics={num_ext.get('firms_with_numeric_metrics', 0)}",
    )

    formulas = summary.get("formulas_used") or {}
    if formulas:
        print("Formulas Used:")
        for k, v in formulas.items():
            print(f"  - {k}: {v}")

    rels = summary.get("empirical_relationships") or {}
    print("Empirical Relationships:")
    for rel_name, stats in rels.items():
        if rel_name == "debt_tertile_table":
            continue
        print(f"  - {rel_name}: {stats}")

    tiers = rels.get("debt_tertile_table") or []
    print("Debt Tertile Table:", tiers if tiers else "None (no paired debt & vol/ret rows)")

    if os.path.exists(csv_path):
        with open(csv_path, encoding="utf-8-sig", errors="replace") as f:
            rows = list(csv.DictReader(f))
        print(f"Firm Numeric Table Rows ({len(rows)}):")
        for r in rows[:15]:
            print(" ", r)


if __name__ == "__main__":
    print_q9_numeric_summary()
