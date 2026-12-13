import os
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

COLOR_MEANINGS_MD = [
    "## Chart Colors and Lines Meaning (Plain Language, No Abbreviations)",
    "",
    "- **Blue:** Shows a value above zero (`0.000`), meaning a positive value or upward direction.",
    "- **Red:** Shows a value below zero (`0.000`), meaning a negative value or downward direction.",
    "- **Thick Black Horizontal Line:** Marks the zero (`0.000`) baseline between positive and negative values.",
    "- **Light Gray Horizontal Lines:** Help compare each bar height against the numbers on the left axis.",
    "- **Light Gray Chart Area:** The inner plotting area where all bars and lines are drawn.",
    "- **White Outer Background:** Keeps the chart clean and easy to read.",
]

HOW_CALCULATED_MD = [
    "## How Calculations Were Performed",
    "",
    "1. **Data Cleaning and Preparation:** Company codes, names, market segments, market capitalization, share price, trading volume, profitability percentage, valuation ratio, daily return, price volatility, and derived indicators across **167 semiconductor companies** were checked and cleaned so missing or invalid numbers did not break calculations.",
    "2. **Relationship and Rank Checks:** Pairwise relationships were measured using straight-line correlation and rank-order correlation (`1st` to `167th` rank) so extreme company values do not distort the overall pattern.",
    "3. **Group and Share Comparisons:** Companies were ranked by market size, concentration and leading-firm shares were calculated, and weighted vs. unweighted group averages were compared.",
    "4. **Conclusion and Confidence Rating:** Clear findings, one-sentence summaries, and confidence levels based on data availability were recorded for every question.",
]

QUESTION_CONCLUSIONS = {
    1: "Conclusion for Question 1: Leading semiconductor companies hold most of the sector's value, so top-ranked firms sit at the center of sector size and concentration.",
    2: "Conclusion for Question 2: Return differences across semiconductor companies are noticeable, which makes choosing the right company important inside the sector.",
    3: "Conclusion for Question 3: Company size and trading activity move strongly together, while daily returns also reflect individual company differences.",
    4: "Conclusion for Question 4: High-volume firms differ from the overall average, although higher volume does not automatically create higher price swings on its own.",
    5: "Conclusion for Question 5: Higher profitability tends to align with higher valuation multiples, while very large firms show more moderate percentage ratios.",
    6: "Conclusion for Question 6: Strong market reaction shocks align closely with daily stock movement, showing clear price response when news and volume combine.",
    7: "Conclusion for Question 7: Average and middle (`Median`) reaction values stay very close to zero, showing no strong one-sided shift in the cross-sectional data.",
    8: "Conclusion for Question 8: Heavier capital and debt load aligns with lower return on equity, showing a trade-off between financial load and profit return.",
    9: "Conclusion for Question 9: The book-value multiple moves with capital load and opposite to profitability, helping separate firm profiles across the sector.",
}


def main() -> None:
    out_root = os.path.join(_ROOT, "2-natijalar")
    os.makedirs(out_root, exist_ok=True)
    updated_count = 0

    for q_idx in range(1, 10):
        q_md = os.path.join(out_root, f"question_{q_idx}", f"question_{q_idx}_result.md")
        if os.path.exists(q_md):
            with open(q_md, encoding="utf-8") as f:
                txt = f.read()
            add_block = [
                "",
                "## Question Conclusion",
                QUESTION_CONCLUSIONS[q_idx],
                "",
                *COLOR_MEANINGS_MD,
                "",
                *HOW_CALCULATED_MD,
            ]
            marker = "## Question Conclusion"
            if marker in txt:
                txt = txt[: txt.index(marker)].rstrip()
            with open(q_md, "w", encoding="utf-8") as f:
                f.write(txt + "\n" + "\n".join(add_block) + "\n")
            updated_count += 1

    readme_p = os.path.join(out_root, "README.md")
    if os.path.exists(readme_p):
        with open(readme_p, encoding="utf-8") as f:
            rtxt = f.read()
        rmarker = "## Chart Colors and Lines Meaning (Plain Language, No Abbreviations)"
        if rmarker in rtxt:
            rtxt = rtxt[: rtxt.index(rmarker)].rstrip()
        q_sum_lines = ["", "## Conclusions for All Questions (1 to 9)", ""]
        for q_idx in range(1, 10):
            q_sum_lines.append(f"- {QUESTION_CONCLUSIONS[q_idx]}")
        full_append = "\n".join([*COLOR_MEANINGS_MD, "", *HOW_CALCULATED_MD, *q_sum_lines])
        with open(readme_p, "w", encoding="utf-8") as f:
            f.write(rtxt + "\n" + full_append + "\n")
        updated_count += 1

    print(f"Updated {updated_count} files inside 2-natijalar with color meanings, calculation steps, and question conclusions.")
    push_to_github("Add plain-language chart color meanings, calculation steps, and conclusions across 2-natijalar")


if __name__ == "__main__":
    main()
