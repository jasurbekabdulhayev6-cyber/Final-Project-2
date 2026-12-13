"""Standalone analysis script for Question 4: Volume Spikes and Subsequent Price Action."""
import csv
import json
import os

_HERE = os.path.abspath(os.path.dirname(__file__))


def main() -> None:
    metrics_p = os.path.join(_HERE, "q4_metrics.json")
    table_p = os.path.join(_HERE, "q4_table.csv")
    if os.path.exists(metrics_p):
        with open(metrics_p, encoding="utf-8") as f:
            data = json.load(f)
        print("Question 4:", "What happens to semiconductor stock prices after a sharp volume spike, and does it differ from the market?")
        print("One-sentence summary:", data.get("one_sentence_summary"))
        print("Confidence level:", data.get("confidence_level"))
    if os.path.exists(table_p):
        with open(table_p, encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        print(f"Loaded {len(rows)} metric rows from {os.path.basename(table_p)}.")


if __name__ == "__main__":
    main()
