"""Standalone analysis script for Question 8: Debt Load and Price Volatility."""
import csv
import json
import os

_HERE = os.path.abspath(os.path.dirname(__file__))


def main() -> None:
    metrics_p = os.path.join(_HERE, "q8_metrics.json")
    table_p = os.path.join(_HERE, "q8_table.csv")
    if os.path.exists(metrics_p):
        with open(metrics_p, encoding="utf-8") as f:
            data = json.load(f)
        print("Question 8:", "Were companies with higher debt ratios more volatile within the sector?")
        print("One-sentence summary:", data.get("one_sentence_summary"))
        print("Confidence level:", data.get("confidence_level"))
    if os.path.exists(table_p):
        with open(table_p, encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        print(f"Loaded {len(rows)} metric rows from {os.path.basename(table_p)}.")


if __name__ == "__main__":
    main()
