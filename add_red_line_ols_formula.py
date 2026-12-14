import os
import re
import shutil
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

import complete_presentation_all_in_one as base_mod
from sync_github import push_to_github

# 1. Add the Red Dashed Line (OLS Average Direction Line) formula & variable spec cleanly
OLS_SPEC = (
    r"\hat{Y} = \beta_0 + \beta_1 X",
    [
        "Y_hat = predicted average value on the vertical axis",
        "X = indicator on the horizontal axis",
        "beta_1 = slope (upward or downward trend direction)",
        "beta_0 = intercept",
        "X_bar, Y_bar = sample means of X and Y",
        "n = number of companies (167)",
    ],
    [
        ("v-blue", r"$\hat{Y}$", "predicted average value (vertical axis)"),
        ("v-green", r"$X$", "indicator (horizontal axis)"),
        ("v-amber", r"$\beta_1$", "slope (trend direction)"),
        ("v-purple", r"$\beta_0$", "intercept"),
        ("v-slate", r"$\bar{X}, \bar{Y}$", "sample means"),
        ("v-blue", r"$n$", "number of companies (167)"),
    ],
)

base_mod.FORMULA_SPECS.append(OLS_SPEC)

RED_LINE_SECTION = "\n".join([
    "### Red Dashed Line = Average Direction Line (OLS Linear Regression Line)",
    "- **Meaning:** It is the OLS best-fit regression line ($\\hat{Y} = \\beta_0 + \\beta_1 X$) drawn across the scatter plots that minimizes the squared vertical distances ($\\min \\sum_{i=1}^{n} (Y_i - \\hat{Y}_i)^2$) from all data points to show the overall average trend.",
    "",
    "$$\\hat{Y} = \\beta_0 + \\beta_1 X, \\qquad \\beta_1 = \\frac{\\sum_{i=1}^{n} (X_i - \\bar{X})(Y_i - \\bar{Y})}{\\sum_{i=1}^{n} (X_i - \\bar{X})^2}, \\qquad \\beta_0 = \\bar{Y} - \\beta_1 \\bar{X}$$",
    "",
    "> **Variables:** Y_hat = predicted average value on the vertical axis | X = indicator on the horizontal axis | beta_1 = slope (upward or downward trend direction) | beta_0 = intercept | X_bar, Y_bar = sample means of X and Y | n = number of companies (167)",
    "",
    "---",
    "",
])


def inject_red_line_formula(md_text: str) -> str:
    # Remove old block if re-run so it never duplicates
    cleaned = re.sub(
        r"### Red Dashed Line = Average Direction Line \(OLS Linear Regression Line\).*?\n---\n\n",
        "",
        md_text,
        flags=re.DOTALL,
    )
    # Insert right before "## Question 1:"
    if "## Question 1:" in cleaned:
        return cleaned.replace("## Question 1:", RED_LINE_SECTION + "## Question 1:", 1)
    return cleaned + "\n\n" + RED_LINE_SECTION


def main() -> None:
    targets = [
        os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md"),
        os.path.join(_ROOT, "FINAL_PRESENTATION.md"),
        os.path.join(base_mod.PKG_DIR, "2-natijalar", "FINAL_PRESENTATION.md"),
        os.path.join(base_mod.PKG_DIR, "FINAL_PRESENTATION.md"),
    ]
    for fp in targets:
        if os.path.exists(fp):
            with open(fp, encoding="utf-8") as f:
                txt = f.read()
            new_txt = inject_red_line_formula(txt)
            with open(fp, "w", encoding="utf-8") as f:
                f.write(new_txt)
            print("Updated:", os.path.relpath(fp, _ROOT))

    primary_md = os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md")
    if not os.path.exists(primary_md):
        primary_md = os.path.join(_ROOT, "FINAL_PRESENTATION.md")

    base_mod.export_pdf(primary_md)
    push_to_github("Add OLS Red Dashed Line (Average Direction Line) formula and variable labels")


if __name__ == "__main__":
    main()
