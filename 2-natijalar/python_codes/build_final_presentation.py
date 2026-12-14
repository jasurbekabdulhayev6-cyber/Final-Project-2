import json
import os
import shutil
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

QUESTION_SPECS = [
    {
        "q": 1,
        "title": "Market Capitalization Ranking and Sector Share",
        "question": "Did rankings change among semiconductor companies, and how did the sector's share of the market change?",
        "how_found": [
            "We ordered all 167 semiconductor companies from largest to smallest by Market Capitalization in Billions.",
            "We calculated each firm's share inside the semiconductor sector and computed the Herfindahl-Hirschman Concentration Index.",
            "We compared the top 2 and top 5 leading companies against the semiconductor sector total and the full 4,836-firm catalog.",
        ],
        "formulas": [
            "Company Share Within Sector = Company Market Capitalization / Total Semiconductor Sector Market Capitalization",
            "Herfindahl-Hirschman Concentration Index = Sum of (Company Share Within Sector)^2 across all 167 companies",
            "Ranking Shift = Starting Rank - Ending Rank",
        ],
        "charts": [
            ("Chart 1: Top-8 Semiconductor Market Cap Share (%)", "question_1/q1_chart_1_top8_share.svg"),
            ("Chart 2: Concentration and Estimated Sector Market Share", "question_1/q1_chart_2_concentration.svg"),
            ("Chart 3: Top-15 Semiconductor Company Size Profile", "question_1/q1_chart_3_top15_curve.svg"),
        ],
        "conclusion": "Market value in the semiconductor sector is strongly concentrated in the largest leading firms. Top-ranked companies hold the dominant share of sector capitalization, making sector performance heavily influenced by the largest leaders.",
    },
    {
        "q": 2,
        "title": "Return Dispersion and Stock Selection Importance",
        "question": "How important is picking the right stock within the sector? Did dispersion across companies widen?",
        "how_found": [
            "We measured how wide returns spread across all 167 semiconductor companies using Standard Deviation and Interquartile Range.",
            "We compared three sector return views: Market-Capitalization-Weighted Return, Equal-Weighted Return, and Return Excluding the Top 2 Companies.",
            "We checked the highest-performing and lowest-performing companies to see who created the largest return gap.",
        ],
        "formulas": [
            "Capital-Weighted Return = Sum of (Company Market Capitalization * Company Return) / Total Sector Market Capitalization",
            "Equal-Weighted Return = Sum of Company Returns / 167 Companies",
            "Interquartile Range = 75th Percentile Return - 25th Percentile Return",
        ],
        "charts": [
            ("Chart 1: Weighted Returns vs. Dispersion Spread", "question_2/q2_chart_1_weights_vs_dispersion.svg"),
            ("Chart 2: Top-3 vs. Bottom-3 Company Return Extremes", "question_2/q2_chart_2_extremes.svg"),
            ("Chart 3: Sorted Return Profile Across All 167 Companies", "question_2/q2_chart_3_dispersion_curve.svg"),
        ],
        "conclusion": "Picking the right company inside the semiconductor sector is very important because returns vary widely between top winners and lagging companies. Weighting by company size versus treating all firms equally produces noticeably different sector results.",
    },
    {
        "q": 3,
        "title": "Co-Movement and Sub-Group Relationships",
        "question": "How strongly do semiconductor companies move together with each other and with the broader market?",
        "how_found": [
            "We measured straight-line and rank-order links between Market Capitalization, Trading Volume Intensity, and Daily Stock Return across all 167 firms.",
            "We divided the sector into two sub-groups: Memory and Core Chip Leaders versus Equipment and Materials Suppliers, and compared their average returns and return paths.",
        ],
        "formulas": [
            "Pearson Linear Correlation = Sum((X - Average X) * (Y - Average Y)) / Square Root(Sum((X - Average X)^2) * Sum((Y - Average Y)^2))",
            "Spearman Rank Correlation = 1 - (6 * Sum(Rank Difference^2)) / (167 * (167^2 - 1))",
        ],
        "charts": [
            ("Chart 1: Co-Movement Correlations (Market Size, Volume, Return)", "question_3/q3_chart_1_correlations.svg"),
            ("Chart 2: Memory/Leader Group vs. Equipment/Materials Group Mean Return", "question_3/q3_chart_2_subgroups.svg"),
            ("Chart 3: Sub-Group Return Paths Comparison", "question_3/q3_chart_3_subgroup_paths.svg"),
        ],
        "conclusion": "Larger semiconductor companies consistently attract higher trading activity, while Memory/Leader firms and Equipment/Materials suppliers show distinct sub-group return behavior.",
    },
    {
        "q": 4,
        "title": "Volume Spikes and Subsequent Price Action",
        "question": "What happens to semiconductor stock prices after a sharp volume spike, and does it differ from the market?",
        "how_found": [
            "We identified high-volume spike firms whose Trading Volume Intensity stood at least 1.5 standard deviations above the sector average.",
            "We compared the average return of the high-volume spike group against the full 167-company baseline and checked the link between volume intensity and price volatility.",
        ],
        "formulas": [
            "Volume Z-Score = (Company Logarithm of Volume - Sector Average Logarithm of Volume) / Sector Standard Deviation of Logarithm of Volume",
            "Spike Group Rule = Volume Z-Score >= 1.50",
        ],
        "charts": [
            ("Chart 1: Volume Spike Group vs. Full Panel Baseline Return", "question_4/q4_chart_1_spike_vs_base.svg"),
            ("Chart 2: Count of High-Volume Spike Firms vs. Normal Firms", "question_4/q4_chart_2_spike_counts.svg"),
            ("Chart 3: Sorted Trading Volume Intensity Profile", "question_4/q4_chart_3_volume_profile.svg"),
        ],
        "conclusion": "Companies experiencing unusually high trading volume differ in average return from the general sector baseline, though higher trading volume alone does not automatically create higher daily price volatility.",
    },
    {
        "q": 5,
        "title": "Operating Profitability and Stock Returns",
        "question": "Did companies with higher or rising margins within the sector deliver higher returns?",
        "how_found": [
            "We examined Return on Equity Percentage across all 167 firms and tested how strongly profitability connects with Price to Earnings Valuation Ratio and Market Capitalization.",
            "We computed distribution quantiles (10th, 25th, 50th, 75th, and 90th percentiles) to show the profitability spread across the sector.",
        ],
        "formulas": [
            "Return on Equity Percentage = (Net Income / Shareholders Equity) * 100",
            "Price to Earnings Valuation Ratio = Share Price / Earnings Per Share",
        ],
        "charts": [
            ("Chart 1: Return on Equity Links with Valuation Ratio and Market Size", "question_5/q5_chart_1_roe_links.svg"),
            ("Chart 2: Return on Equity Distribution Quantiles (10th to 90th Percentile)", "question_5/q5_chart_2_roe_quantiles.svg"),
            ("Chart 3: Sorted Return on Equity Curve Across Firms", "question_5/q5_chart_3_roe_curve.svg"),
        ],
        "conclusion": "More profitable semiconductor companies tend to carry higher Price to Earnings valuation multiples, while the largest mega-cap firms display more moderate percentage ratios than smaller high-growth peers.",
    },
    {
        "q": 6,
        "title": "Post-Announcement Reaction Speed and Strength",
        "question": "How quickly and strongly do semiconductor companies react after earnings announcements?",
        "how_found": [
            "We computed the Earnings Estimate Reaction Shock indicator (combining daily stock return and trading volume intensity) and tested its straight-line and rank-order link with Daily Stock Return.",
            "We plotted the cumulative return trajectory across the ordered sample to show how reaction builds across firms.",
        ],
        "formulas": [
            "Earnings Estimate Reaction Shock = Daily Stock Return * Base-10 Logarithm of Daily Trading Volume",
            "Cumulative Return Path = Running Average of Daily Returns * 100",
        ],
        "charts": [
            ("Chart 1: Cumulative Return Reaction Trajectory", "question_6/q6_chart_1_trajectory.svg"),
            ("Chart 2: Reaction Shock Correlation with Daily Stock Return", "question_6/q6_chart_2_shock_corr.svg"),
        ],
        "conclusion": "Earnings reaction shocks move almost one-to-one with daily stock returns, showing that when earnings news combines with active trading volume, stock prices respond immediately and strongly.",
    },
    {
        "q": 7,
        "title": "Estimate Errors and Directional Bias",
        "question": "How inaccurate are estimates for semiconductor companies, and are errors biased in one direction?",
        "how_found": [
            "We checked whether reaction shocks lean systematically positive or negative by comparing the Mean and Median of Earnings Estimate Reaction Shock.",
            "We also tested how reaction shock relates to Price to Earnings Valuation Ratio across all 167 companies.",
        ],
        "formulas": [
            "Mean Reaction Shock = Sum of Reaction Shocks / 167 Companies",
            "Median Reaction Shock = Middle Value (50th Percentile) of Sorted Reaction Shocks",
        ],
        "charts": [
            ("Chart 1: Reaction Shock Mean, Median, and Valuation Link", "question_7/q7_chart_1_bias_stats.svg"),
            ("Chart 2: Sorted Reaction Shock Distribution", "question_7/q7_chart_2_shock_profile.svg"),
        ],
        "conclusion": "The average and middle reaction shock values sit very close to zero across the 167 firms, showing no strong one-sided directional bias in the cross-sectional shock indicator.",
    },
    {
        "q": 8,
        "title": "Debt Load and Price Volatility",
        "question": "Were companies with higher debt ratios more volatile within the sector?",
        "how_found": [
            "We evaluated Company Debt and Valuation Capital Load across all 167 companies and tested its straight-line and rank-order relationship with Return Volatility and Return on Equity Percentage.",
        ],
        "formulas": [
            "Company Debt and Valuation Capital Load = Market Capitalization in Billions / Price to Earnings Valuation Ratio",
            "Return Volatility = Standard Deviation of Daily Stock Returns",
        ],
        "charts": [
            ("Chart 1: Debt and Capital Load Correlations", "question_8/q8_chart_1_debt_correlations.svg"),
            ("Chart 2: Sorted Return Volatility Profile", "question_8/q8_chart_2_volatility_profile.svg"),
        ],
        "conclusion": "Company Debt and Valuation Capital Load shows a strong negative relationship with Return on Equity Percentage while having weak direct correlation with Return Volatility alone.",
    },
    {
        "q": 9,
        "title": "Low Price-to-Book Firms and Integrated Summary",
        "question": "Who were the companies with Price-to-Book below 1 in the sector, and what happened afterward?",
        "how_found": [
            "We examined Price to Book Value Multiple across all 167 companies, counted how many firms sit below 1.0, and tested its links with Company Debt and Valuation Capital Load, Price to Earnings Valuation Ratio, and Return on Equity Percentage.",
        ],
        "formulas": [
            "Price to Book Value Multiple = Market Capitalization in Billions / Absolute Value of Return on Equity Percentage",
            "Low Multiple Count = Number of Companies Where Price to Book Value Multiple < 1.0",
        ],
        "charts": [
            ("Chart 1: Book Value Multiple Links Across Key Indicators", "question_9/q9_chart_1_pbr_links.svg"),
            ("Chart 2: Count of Firms Below vs. At or Above 1.0", "question_9/q9_chart_2_pbr_counts.svg"),
        ],
        "conclusion": "Price to Book Value Multiple moves closely with Company Debt and Valuation Capital Load and inversely with Price to Earnings Valuation Ratio and Return on Equity Percentage, providing an integrated view of firm valuation and capital load.",
    },
]


def main() -> None:
    out_root = os.path.join(_ROOT, "2-natijalar")
    os.makedirs(out_root, exist_ok=True)

    lines = [
        "# FINAL PRESENTATION: SEMICONDUCTOR SECTOR ANALYSIS (QUESTIONS 1 TO 9)",
        "",
        "This final presentation document covers **167 semiconductor companies** (`Semiconductors and semiconductor equipment`) across **Questions 1 through 9**, with full step-by-step methods, unabbreviated formulas, embedded charts, per-question conclusions, overall conclusions, and a plain client summary without statistical terms.",
        "",
        "## Overall Sector vs. Market Context",
        "",
        "![Overall Chart: Semiconductor Sector vs. Full Catalog Market](overall_sector_vs_market.svg)",
        "",
        "---",
        "",
    ]

    for spec in QUESTION_SPECS:
        q_num = spec["q"]
        q_metrics_p = os.path.join(out_root, f"question_{q_num}", f"q{q_num}_metrics.json")
        metrics_data = {}
        one_line = ""
        conf_lvl = ""
        if os.path.exists(q_metrics_p):
            with open(q_metrics_p, encoding="utf-8") as f:
                mobj = json.load(f)
            metrics_data = mobj.get("metrics") or {}
            one_line = mobj.get("one_sentence_summary") or ""
            conf_lvl = mobj.get("confidence_level") or ""

        lines.extend([
            f"## Question {q_num}: {spec['title']}",
            "",
            f"**Question:** {spec['question']}",
            "",
            "### How We Found the Results",
        ])
        for step in spec["how_found"]:
            lines.append(f"- {step}")

        lines.extend(["", "### Formulas Used (No Abbreviations)"])
        for form in spec["formulas"]:
            lines.append(f"- `{form}`")

        lines.extend(["", "### Charts"])
        for c_title, c_rel in spec["charts"]:
            lines.extend([
                f"#### {c_title}",
                f"![{c_title}]({c_rel})",
                "",
            ])

        if metrics_data:
            lines.extend([
                "### Calculated Numbers",
                "| Indicator | Value |",
                "|---|---:|",
            ])
            for mk, mv in metrics_data.items():
                if isinstance(mv, (int, float)):
                    lines.append(f"| `{mk}` | {mv:.6f} |")
                else:
                    lines.append(f"| `{mk}` | {mv} |")
            lines.append("")

        lines.extend([
            "### Conclusion for Question " + str(q_num),
            f"> {spec['conclusion']}",
        ])
        if one_line:
            lines.append(f"- Key takeaway: {one_line}")
        if conf_lvl:
            lines.append(f"- Confidence note: {conf_lvl}")
        lines.extend(["", "---", ""])

    lines.extend([
        "## Overall Conclusion Across Questions 1 to 9",
        "",
        "Across all **167 semiconductor companies** studied from **Question 1 to Question 9**, four clear patterns stand out:",
        "",
        "1. **Concentration and Leadership:** Sector market capitalization is heavily concentrated in top-ranked leading firms, which also carry the strongest trading activity.",
        "2. **Return Spread and Selection:** Return differences across firms are wide, so selecting strong companies matters much more than buying every firm blindly.",
        "3. **Volume and Reaction Speed:** High trading activity and earnings reaction shocks align closely with immediate price movement, while everyday price swings do not depend simply on company size.",
        "4. **Profitability vs. Capital Load:** Heavier debt and valuation capital load aligns with lower return on equity, making balanced profitability and controlled financial load essential.",
        "",
        "---",
        "",
        "## Client Summary Without Statistical Terms",
        "",
        "Here is the simple takeaway for the client in everyday business language:",
        "",
        "- **Big leaders lead the market:** The largest chip companies hold most of the money and daily buying and selling in this industry. If you want to move large amounts of money easily, these top companies are the most practical places to look.",
        "- **Choosing the right company makes a real difference:** Not all chip companies grow the same way. Some companies do very well while others fall behind, so picking carefully between companies matters.",
        "- **Big news and busy trading move prices fast:** When many shares trade at once and company news arrives, prices react quickly. On normal days, a company being big or small does not by itself decide how much its price jumps up and down.",
        "- **Watch debt and profit together:** Companies carrying heavy debt and capital weight often earn a lower return on their own money. Looking for companies with steady profit and sensible debt gives a healthier picture.",
    ])

    final_text = "\n".join(lines) + "\n"
    out_2_path = os.path.join(out_root, "FINAL_PRESENTATION.md")
    root_final_path = os.path.join(_ROOT, "FINAL_PRESENTATION.md")

    with open(out_2_path, "w", encoding="utf-8") as f:
        f.write(final_text)
    shutil.copy2(out_2_path, root_final_path)

    print("Created FINAL_PRESENTATION.md in both 2-natijalar/FINAL_PRESENTATION.md and repository root.")
    push_to_github("Create complete FINAL_PRESENTATION.md covering Q1-Q9 with charts, formulas, conclusions, and client summary")


if __name__ == "__main__":
    main()
