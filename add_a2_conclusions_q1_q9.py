import json
import os
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

DEFAULT_Q_DIRS = {
    1: "q1_ranking_newcomers",
    2: "q2_momentum_capital_flow",
    3: "q3_dispersion_and_valuation",
    4: "q4_data_quality_coverage",
    5: "q5_profitability_valuation",
    6: "q6_earnings_reaction",
    7: "q7_estimate_errors",
    8: "q8_debt_volatility",
    9: "q9_integrated_analysis",
}

SIMPLE_A2_QUESTIONS = {
    1: "Question 1: Do higher-ranked semiconductor companies have a bigger market size and a higher share price?",
    2: "Question 2: Does higher trading volume connect with bigger market size and daily stock returns?",
    3: "Question 3: How do company market size and share price relate to valuation ratios (PE Ratio and Earnings Yield)?",
    4: "Question 4: Does higher trading volume or bigger company size make daily stock prices move more (volatility)?",
    5: "Question 5: Do more profitable companies (higher ROE) get higher PE valuation ratios and bigger market size?",
    6: "Question 6: How does Earnings Yield (100 / PE) connect with company profit (ROE) and daily stock returns?",
    7: "Question 7: How do earnings and estimate reaction shocks affect daily stock returns, PE ratio, and ROE?",
    8: "Question 8: How does company debt and valuation load affect price volatility, profit (ROE), and market size?",
    9: "Question 9: How do the Price-to-Book (PBR) proxy, debt load, estimate shock, PE ratio, and ROE work together?",
}

SIMPLE_A2_FORMULAS = [
    "- **OLS Linear Regression:** `Y = b0 + b1 * X + e` (We use this line to see how `Y` changes when `X` grows by 1 unit across `N = 167` companies.)",
    "- **Pearson Correlation (`r`):** `r = sum((X - X_mean)*(Y - Y_mean)) / sqrt(sum((X - X_mean)^2) * sum((Y - Y_mean)^2))` (Measures straight-line link from `-1` to `+1`.)",
    "- **Spearman Rank Correlation (`rho`):** `rho = 1 - (6 * sum(d^2)) / (N * (N^2 - 1))` (Measures rank-order link so extreme values do not distort the result.)",
    "- **Adjusted R-squared (`Adj R2`):** `Adj_R2 = 1 - ((1 - R2) * (N - 1) / (N - 2))` (Shows how much of `Y` is explained by `X`.)",
    "- **Statistical Significance (`t` and `p`):** `t = b1 / SE(b1)` (If `p < 0.05`, the link is statistically real, marked with `**` or `***`; if `p >= 0.10`, it is not significant, marked `ns`.)",
    "- **Proxy Formulas:** `proxy_debt_valuation_load = market_cap_b / pe_ratio`; `proxy_estimate_reaction_shock = daily_return * log10(volume)`; `proxy_pbr_book_multiple = market_cap_b / |roe_pct|`.",
]


def get_q_dir(q_num: int) -> str:
    prefix = f"q{q_num}_"
    for entry in sorted(os.listdir(_ROOT)):
        full = os.path.join(_ROOT, entry)
        if os.path.isdir(full) and entry.lower().startswith(prefix):
            return full
    return os.path.join(_ROOT, DEFAULT_Q_DIRS[q_num])


def describe_strength(r_val: float | None, p_val: float | None) -> str:
    if r_val is None:
        return "no valid link"
    abs_r = abs(r_val)
    direction = "positive (both go up together)" if r_val > 0 else "negative (one goes up, the other goes down)"
    if abs_r >= 0.70:
        strength = "very strong"
    elif abs_r >= 0.40:
        strength = "moderate"
    elif abs_r >= 0.20:
        strength = "weak"
    else:
        strength = "almost zero"
    sig_txt = "statistically significant" if (p_val is not None and p_val < 0.05) else "not statistically significant"
    return f"a {strength} {direction} link ({sig_txt})"


def build_a2_conclusion_block(q_num: int, rels: list[dict]) -> list[str]:
    q_text = SIMPLE_A2_QUESTIONS[q_num]
    lines = [
        "## Research Question & Simple Final Conclusion (A2 Level)",
        "",
        f"### {q_text}",
        "",
        "**Formulas Used in This Analysis:**",
    ]
    lines.extend(SIMPLE_A2_FORMULAS)
    lines.extend([
        "",
        "**Clear Evidence & Findings (`N = 167` Semiconductor Companies):**",
    ])

    strong_notes = []
    for rel in rels:
        pair = rel.get("pair", "")
        r_v = rel.get("pearson_r")
        rho_v = rel.get("spearman_rho")
        adj_r2 = rel.get("adj_r2")
        b1 = rel.get("beta1_slope")
        b0 = rel.get("beta0_intercept")
        t_st = rel.get("t_stat")
        p_v = rel.get("p_value")
        sig = rel.get("significance", "ns")
        rmse = rel.get("rmse")
        desc = describe_strength(r_v, p_v)

        lines.append(
            f"- **{pair}:** There is {desc}. "
            f"Exact numbers: `Pearson r = {r_v}`, `Spearman rho = {rho_v}`, `Adj R2 = {adj_r2}`, "
            f"`OLS line: Y = {b0} + ({b1}) * X`, `t = {t_st}`, `p = {p_v}` (`{sig}`), `RMSE = {rmse}`."
        )
        if r_v is not None and abs(r_v) >= 0.50 and (p_v is not None and p_v < 0.05):
            strong_notes.append(f"`{pair}` (`r = {r_v}`, `p = {p_v}`)")

    lines.append("")
    if strong_notes:
        lines.append(
            f"**Final Answer for Q{q_num}:** Yes, the data (`N = 167`) gives clear evidence for strong relationships in "
            + ", ".join(strong_notes)
            + ". Other pairs with high `p-value` (`ns`) show little or no direct linear effect."
        )
    else:
        lines.append(
            f"**Final Answer for Q{q_num}:** Across all `N = 167` semiconductor firms, the tested pairs show weak or "
            "statistically non-significant linear links (`p >= 0.05`), meaning these variables move mostly independently."
        )
    return lines


def main() -> None:
    all_readme_sections = [
        "",
        "## Simple Final Conclusions for All Questions (Q1 - Q9, A2 English)",
        "",
        "Below is the research question, the formulas used, and the exact numerical conclusion for every question (`N = 167` semiconductor companies).",
    ]

    updated_reports = []
    for q_num in range(1, 10):
        out_sub = os.path.join(get_q_dir(q_num), "outputs")
        pfx = f"q{q_num}"
        json_p = os.path.join(out_sub, f"{pfx}_econometric_results.json")
        md_p = os.path.join(out_sub, f"{pfx}_report.md")

        if not os.path.exists(json_p):
            continue
        with open(json_p, encoding="utf-8") as f:
            jobj = json.load(f)
        rels = jobj.get("regression_and_correlation_results") or []

        block = build_a2_conclusion_block(q_num, rels)

        # Save clean A2 conclusion inside JSON too
        jobj["research_question_simple_en"] = SIMPLE_A2_QUESTIONS[q_num]
        jobj["final_conclusion_a2_en"] = "\n".join(block)
        with open(json_p, "w", encoding="utf-8") as f:
            json.dump(jobj, f, indent=2, ensure_ascii=False)

        # Prepend Research Question & Final Conclusion to top of each qX_report.md
        if os.path.exists(md_p):
            with open(md_p, encoding="utf-8") as f:
                old_md = f.read()
            marker = "## Research Question & Simple Final Conclusion (A2 Level)"
            if marker in old_md:
                idx = old_md.find("---\n\n# ")
                if idx != -1:
                    old_md = old_md[idx + 5:]
            new_md = "\n".join(block) + "\n\n---\n\n" + old_md.lstrip()
            with open(md_p, "w", encoding="utf-8") as f:
                f.write(new_md)
            updated_reports.append(os.path.relpath(md_p, _ROOT))

        all_readme_sections.append("")
        all_readme_sections.extend(block)

        # Print concise preview to terminal
        print(f"=== Q{q_num} ADDED ===")
        print(" ", SIMPLE_A2_QUESTIONS[q_num])
        print(" ", block[-1])

    # Update root README.md with all 9 questions and A2 conclusions
    readme_p = os.path.join(_ROOT, "README.md")
    if os.path.exists(readme_p):
        with open(readme_p, encoding="utf-8") as f:
            rmd = f.read()
        rmarker = "## Simple Final Conclusions for All Questions (Q1 - Q9, A2 English)"
        if rmarker in rmd:
            rmd = rmd[:rmd.index(rmarker)].rstrip()
        with open(readme_p, "w", encoding="utf-8") as f:
            f.write(rmd.rstrip() + "\n" + "\n".join(all_readme_sections) + "\n")

    print(f"\nUpdated {len(updated_reports)} question reports and README.md with A2 English questions, formulas, and conclusions.")
    push_to_github("Add simple A2 English research questions, formulas, and evidence-based conclusions to Q1-Q9 and README")


if __name__ == "__main__":
    main()
