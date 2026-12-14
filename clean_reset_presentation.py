import base64
import html
import os
import re
import shutil
import subprocess
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

DESKTOP_DIR = os.path.join(os.path.expanduser("~"), "Desktop")
PKG_DIR = os.path.join(DESKTOP_DIR, "Final_Project_Package")


def find_browser() -> str | None:
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return shutil.which("msedge") or shutil.which("chrome")


def embed_image_data_uri(img_rel_path: str, base_dir: str) -> str:
    clean_rel = img_rel_path.strip().replace("/", os.sep)
    search_paths = [
        os.path.join(base_dir, clean_rel),
        os.path.join(_ROOT, "2-natijalar", clean_rel),
        os.path.join(_ROOT, clean_rel),
        os.path.join(PKG_DIR, "2-natijalar", clean_rel),
        os.path.join(PKG_DIR, clean_rel),
    ]
    for p in search_paths:
        if os.path.exists(p):
            with open(p, "rb") as f:
                b64 = base64.b64encode(f.read()).decode("ascii")
            mime = "image/svg+xml" if p.lower().endswith(".svg") else "image/png"
            return f"data:{mime};base64,{b64}"
    return img_rel_path


def inline_format(text: str) -> str:
    math_spans: list[str] = []

    def _save_math(m: re.Match) -> str:
        math_spans.append(m.group(0))
        return f"@@MATH{len(math_spans) - 1}@@"

    text = re.sub(r"\$(.+?)\$", _save_math, text)
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)

    for idx, m_str in enumerate(math_spans):
        text = text.replace(f"@@MATH{idx}@@", m_str)
    return text


def md_to_html(md_text: str, base_dir: str) -> str:
    lines = md_text.splitlines()
    out: list[str] = []
    in_ul = False
    in_blockquote = False
    in_math_block = False
    math_buf: list[str] = []

    def close_blocks():
        nonlocal in_ul, in_blockquote
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_blockquote:
            out.append("</blockquote>")
            in_blockquote = False

    for raw_line in lines:
        line = raw_line.rstrip()

        if line.strip().startswith("$$") and line.strip().endswith("$$") and len(line.strip()) > 4:
            close_blocks()
            out.append(f'<div class="math-block">{line.strip()}</div>')
            continue
        if line.strip() == "$$":
            close_blocks()
            if not in_math_block:
                in_math_block = True
                math_buf = []
            else:
                in_math_block = False
                out.append('<div class="math-block">$$\n' + "\n".join(math_buf) + "\n$$</div>")
            continue
        if in_math_block:
            math_buf.append(line)
            continue

        if not line.strip():
            close_blocks()
            continue

        if line.strip() == "---":
            close_blocks()
            out.append("<hr/>")
            continue

        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", line.strip())
        if m_img:
            close_blocks()
            alt = html.escape(m_img.group(1))
            src = embed_image_data_uri(m_img.group(2), base_dir)
            out.append(f'<div class="chart-box"><img src="{src}" alt="{alt}"/></div>')
            continue

        if line.startswith("# "):
            close_blocks()
            out.append(f"<h1>{inline_format(line[2:])}</h1>")
            continue
        if line.startswith("## "):
            close_blocks()
            out.append(f"<h2>{inline_format(line[3:])}</h2>")
            continue
        if line.startswith("### "):
            close_blocks()
            out.append(f"<h3>{inline_format(line[4:])}</h3>")
            continue

        if line.startswith("> "):
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if not in_blockquote:
                out.append("<blockquote>")
                in_blockquote = True
            out.append(f"<p>{inline_format(line[2:])}</p>")
            continue

        if line.lstrip().startswith("- "):
            if in_blockquote:
                out.append("</blockquote>")
                in_blockquote = False
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{inline_format(line.lstrip()[2:])}</li>")
            continue

        close_blocks()
        out.append(f"<p>{inline_format(line)}</p>")

    close_blocks()
    return "\n".join(out)


def export_pdf(md_path: str) -> None:
    browser = find_browser()
    if not browser:
        print("Edge yoki Chrome brauzeri topilmadi.")
        return

    with open(md_path, encoding="utf-8") as f:
        md_content = f.read()

    body_html = md_to_html(md_content, os.path.dirname(md_path))
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>FINAL_PRESENTATION</title>
<script>
window.MathJax = {{
  tex: {{ inlineMath: [['$', '$']], displayMath: [['$$', '$$']] }},
  svg: {{ fontCache: 'global' }}
}};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
<style>
  @page {{ size: A4; margin: 14mm 14mm 14mm 14mm; }}
  body {{
    font-family: Arial, Helvetica, sans-serif;
    color: #111827;
    line-height: 1.55;
    font-size: 11pt;
    margin: 0;
    padding: 0;
  }}
  h1 {{ font-size: 17.5pt; color: #0f172a; border-bottom: 2px solid #2563eb; padding-bottom: 6px; }}
  h2 {{ font-size: 14pt; color: #1e3a8a; margin-top: 20px; border-bottom: 1px solid #cbd5e1; padding-bottom: 4px; page-break-after: avoid; }}
  h3 {{ font-size: 11.5pt; color: #1f2937; margin-top: 12px; margin-bottom: 5px; page-break-after: avoid; }}
  p, li {{ margin: 4px 0; }}
  ul {{ padding-left: 20px; }}
  code {{ background: #f1f5f9; padding: 1px 4px; border-radius: 3px; font-family: Consolas, monospace; font-size: 10pt; }}
  blockquote {{
    background: #eff6ff;
    border-left: 4px solid #2563eb;
    margin: 10px 0;
    padding: 8px 12px;
    border-radius: 4px;
  }}
  .math-block {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    padding: 8px 12px;
    margin: 8px 0;
    border-radius: 6px;
    text-align: center;
  }}
  .chart-box {{
    text-align: center;
    margin: 10px 0;
    page-break-inside: avoid;
  }}
  .chart-box img {{
    max-width: 100%;
    height: auto;
    border: 1px solid #e5e7eb;
    border-radius: 6px;
  }}
  hr {{ border: none; border-top: 1px solid #cbd5e1; margin: 16px 0; }}
</style>
</head>
<body>
{body_html}
</body>
</html>
"""

    os.makedirs(PKG_DIR, exist_ok=True)
    html_tmp = os.path.join(_ROOT, "_temp_clean_reset.html")
    desktop_pdf = os.path.join(DESKTOP_DIR, "FINAL_PRESENTATION.pdf")
    pkg_pdf = os.path.join(PKG_DIR, "FINAL_PRESENTATION.pdf")
    nat_pdf = os.path.join(PKG_DIR, "2-natijalar", "FINAL_PRESENTATION.pdf")

    with open(html_tmp, "w", encoding="utf-8") as f:
        f.write(full_html)

    file_uri = "file:///" + html_tmp.replace("\\", "/")
    cmd = [
        browser,
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--print-to-pdf-no-header",
        f"--print-to-pdf={desktop_pdf}",
        file_uri,
    ]
    subprocess.run(cmd, check=True)
    shutil.copy2(desktop_pdf, pkg_pdf)
    os.makedirs(os.path.dirname(nat_pdf), exist_ok=True)
    shutil.copy2(desktop_pdf, nat_pdf)

    if os.path.exists(html_tmp):
        os.remove(html_tmp)

    print("PDF tayyor:")
    print("  -", desktop_pdf)
    print("  -", pkg_pdf)


def main() -> None:
    lines = [
        "# FINAL PRESENTATION: QUESTIONS 1 TO 9",
        "",
        "Simple overview of the semiconductor analysis across 167 companies, with formulas, chart descriptions, and a summary after each chart.",
        "",
        "---",
        "",
        "## Question 1: Top-10 Semiconductor Companies and Their Rank Changes",
        "",
        "### Direction & Formulas",
        "- Direction: Track Top-10 companies, see how many stayed, newly entered, or dropped out, and how their ranks shifted.",
        "$$\\text{Rank Change}_i = \\text{StartRank}_i - \\text{EndRank}_i, \\qquad \\text{Share}_i = \\frac{\\text{MarketCap}_i}{\\sum_{j=1}^{167} \\text{MarketCap}_j}$$",
        "",
        "### Chart 1: Top-10 Companies (Stayed vs. New vs. Dropped)",
        "![Question 1 Chart 1](__IMG_Q1_B1__)",
        "- What it shows: Counts of companies that stayed in Top-10, newly entered Top-10, and dropped out.",
        "### Chart Summary",
        "- Shows how much Top-10 leadership changed over time: some leaders remained, while new firms entered and others dropped out.",
        "",
        "### Chart 2: Top-10 Companies Rank Change",
        "![Question 1 Chart 2](__IMG_Q1_B2__)",
        "- What it shows: Upward (`+`) and downward (`-`) rank movement for each Top-10 company.",
        "### Chart Summary",
        "- Shows that companies inside the Top-10 actively move up or down in rank as market values shift.",
        "",
        "---",
        "",
        "## Question 2: Return Differences Across All 167 Companies",
        "",
        "### Direction & Formulas",
        "- Direction: Compare equal-weighted and size-weighted returns and see return spread across size tiers.",
        "$$\\bar{R}_{\\text{EW}} = \\frac{1}{N}\\sum_{i=1}^{N} R_i, \\qquad \\bar{R}_{\\text{VW}} = \\sum_{i=1}^{N} w_i R_i$$",
        "",
        "### Chart 1: Return Line Across All 167 Companies",
        "![Question 2 Chart 1](__IMG_Q2_C1__)",
        "- What it shows: All 167 companies ordered from lowest return to highest return.",
        "### Chart Summary",
        "- Shows a clear gap between lower-return and higher-return companies across the full sector.",
        "",
        "### Chart 2: Return Spread Across Large, Medium, and Small Companies",
        "![Question 2 Chart 2](__IMG_Q2_C2__)",
        "- What it shows: Return range and middle level across large, medium, and small company groups.",
        "### Chart Summary",
        "- Shows that return differences appear across all company size tiers, not in just one group.",
        "",
        "---",
        "",
        "## Question 3: Co-Movement, Size, and Trading Volume",
        "",
        "### Direction & Formulas",
        "- Direction: Check how company size relates to trading volume and compare returns across trading groups.",
        "$$\\log_{10}(\\text{Volume}_i) = \\beta_0 + \\beta_1 \\log_{10}(\\text{MarketCap}_i) + \\varepsilon_i$$",
        "",
        "### Chart 1: Company Size vs. Daily Trading Activity",
        "![Question 3 Chart 1](__IMG_Q3_C1__)",
        "- What it shows: Relationship between company size and daily share trading volume.",
        "### Chart Summary",
        "- Larger companies generally have higher daily trading volume and smoother trading activity.",
        "",
        "### Chart 2: Returns Across High, Medium, and Low Trading Groups",
        "![Question 3 Chart 2](__IMG_Q3_C2__)",
        "- What it shows: Stock returns grouped by high, medium, and low trading volume.",
        "### Chart Summary",
        "- Active trading happens across companies with varied returns, so high volume alone does not fix the return direction.",
        "",
        "---",
        "",
        "## Question 4: Sharp Volume Jumps and Volatility",
        "",
        "### Direction & Formulas",
        "- Direction: Look at trading volume jumps and check how trading activity relates to price swings.",
        "$$\\text{Spike Threshold} = \\mu_V + 1.5\\sigma_V$$",
        "",
        "### Chart 1: Daily Trading Activity vs. Daily Price Swing",
        "![Question 4 Chart 1](__IMG_Q4_C1__)",
        "- What it shows: Daily trading volume compared against daily price swing size.",
        "### Chart Summary",
        "- Higher trading volume does not automatically mean bigger daily price swings.",
        "",
        "### Chart 2: Daily Trading Activity Line Across All 167 Companies",
        "![Question 4 Chart 2](__IMG_Q4_C2__)",
        "- What it shows: Trading volume across all 167 companies against the high-volume jump line.",
        "### Chart Summary",
        "- Most firms sit below the jump line while a smaller group stands out with high trading bursts.",
        "",
        "---",
        "",
        "## Question 5: Profitability (ROE) and Valuation",
        "",
        "### Direction & Formulas",
        "- Direction: See how profitability (`ROE`) relates to market valuation (`PE`).",
        "$$\\text{PE}_i = \\beta_0 + \\beta_1 \\text{ROE}_i + \\varepsilon_i$$",
        "",
        "### Chart 1: Company Profit Rate vs. Market Price Multiple",
        "![Question 5 Chart 1](__IMG_Q5_C1__)",
        "- What it shows: Relationship between profit rate (`ROE`) and price multiple (`PE`).",
        "### Chart Summary",
        "- Stronger profitability generally aligns with higher valuation multiples.",
        "",
        "### Chart 2: Profit Rate Line Across All 167 Companies",
        "![Question 5 Chart 2](__IMG_Q5_C2__)",
        "- What it shows: Profit rate (`ROE`) ordered from lowest to highest across all 167 companies.",
        "### Chart Summary",
        "- Shows a clear difference in profit rate between top-earning and lower-earning companies.",
        "",
        "---",
        "",
        "## Question 6: News Reaction and 21-Day Return Path",
        "",
        "### Direction & Formulas",
        "- Direction: Trace how surprise reaction relates to stock return and how returns move across 21 days (`-10` to `+10`).",
        "$$S_i = R_i \\times \\log_{10}(\\text{Volume}_i), \\qquad \\text{CAR}_i(-10, +10) = \\sum_{t=-10}^{+10} R_{i,t}$$",
        "",
        "### Chart 1: News Surprise Force vs. Stock Return",
        "![Question 6 Chart 1](__IMG_Q6_C1__)",
        "- What it shows: Link between reaction shock and stock return.",
        "### Chart Summary",
        "- Stronger positive or negative reaction shocks match stronger return moves.",
        "",
        "### Chart 2: Total Return Path Over 21 Days (Day -10 to Day +10)",
        "![Question 6 Chart 2](__IMG_Q6_C2__)",
        "- What it shows: Cumulative return path across 21 days for positive and negative reaction groups.",
        "### Chart Summary",
        "- Positive and negative reaction groups separate clearly across the 21-day window.",
        "",
        "---",
        "",
        "## Question 7: Surprise Balance Across All 167 Companies",
        "",
        "### Direction & Formulas",
        "- Direction: Check whether surprises lean one way or stay balanced around zero.",
        "$$\\bar{S} = \\frac{1}{N}\\sum_{i=1}^{N} S_i$$",
        "",
        "### Chart 1: News Surprise Force Across All 167 Companies",
        "![Question 7 Chart 1](__IMG_Q7_C1__)",
        "- What it shows: Surprise force across all 167 companies from lowest to highest.",
        "### Chart Summary",
        "- Surprises cover both negative and positive sides and stay balanced near zero overall.",
        "",
        "---",
        "",
        "## Question 8: Capital Weight, Profit Rate, and Price Swings",
        "",
        "### Direction & Formulas",
        "- Direction: Check how capital weight relates to profit rate (`ROE`) and daily price swings.",
        "$$\\text{ROE}_i = \\alpha_0 + \\alpha_1 \\log_{10}(L_i) + u_i, \\qquad \\text{Volatility}_i = \\gamma_0 + \\gamma_1 \\log_{10}(L_i) + v_i$$",
        "",
        "### Chart 1: Debt & Capital Weight vs. Profit Rate",
        "![Question 8 Chart 1](__IMG_Q8_C1__)",
        "- What it shows: Capital weight compared against profit rate (`ROE`).",
        "### Chart Summary",
        "- Heavier capital weight tends to line up with lower profit rates.",
        "",
        "### Chart 2: Debt & Capital Weight vs. Daily Price Swing",
        "![Question 8 Chart 2](__IMG_Q8_C2__)",
        "- What it shows: Capital weight compared against daily price swing size.",
        "### Chart Summary",
        "- Capital weight has a much smaller link to daily price swings than to profit rate.",
        "",
        "---",
        "",
        "## Question 9: Price-to-Book Ratio (PBR) and Return Groups",
        "",
        "### Direction & Formulas",
        "- Direction: Look at how returns compare across low, medium, and high Price-to-Book groups.",
        "$$\\text{PBR}_i = \\frac{\\text{Market Value}_i}{\\text{Book Value}_i}$$",
        "",
        "### Chart 2: Returns Across Low, Medium, and High Price-to-Book Groups",
        "![Question 9 Chart 2](__IMG_Q9_C2__)",
        "- What it shows: Return spread across low, medium, and high Price-to-Book company groups.",
        "### Chart Summary",
        "- Wide return spreads appear across all Price-to-Book groups, so valuation ratio should be viewed together with profit and risk.",
        "",
        "---",
        "",
        "## Client Summary",
        "",
        "- Top-10 leaders shift over time as company values and ranks change.",
        "- Return differences are wide across sizes and valuation groups, while trading volume is higher in larger companies.",
        "- Profit rate supports valuation, news shocks move returns and trading together, and capital weight affects profit more than daily price swings.",
    ]

    sub_map = {
        "__IMG_Q1_B1__": "question_1/q1_bar_1_top10_turnover.svg",
        "__IMG_Q1_B2__": "question_1/q1_bar_2_top10_rank_changes.svg",
        "__IMG_Q2_C1__": "question_2/q2_chart_1_all_167_returns.svg",
        "__IMG_Q2_C2__": "question_2/q2_chart_2_size_tiers_returns.svg",
        "__IMG_Q3_C1__": "question_3/q3_chart_1_scatter_size_volume.svg",
        "__IMG_Q3_C2__": "question_3/q3_chart_2_liquidity_tiers_returns.svg",
        "__IMG_Q4_C1__": "question_4/q4_chart_1_volume_vs_volatility.svg",
        "__IMG_Q4_C2__": "question_4/q4_chart_2_sorted_volume_167.svg",
        "__IMG_Q5_C1__": "question_5/q5_chart_1_roe_vs_pe_scatter.svg",
        "__IMG_Q5_C2__": "question_5/q5_chart_2_sorted_roe_167.svg",
        "__IMG_Q6_C1__": "question_6/q6_chart_1_shock_vs_return_scatter.svg",
        "__IMG_Q6_C2__": "question_6/q6_chart_2_event_window_path.svg",
        "__IMG_Q7_C1__": "question_7/q7_chart_1_sorted_shocks_167.svg",
        "__IMG_Q8_C1__": "question_8/q8_chart_1_debt_vs_roe_scatter.svg",
        "__IMG_Q8_C2__": "question_8/q8_chart_2_debt_vs_volatility_scatter.svg",
        "__IMG_Q9_C2__": "question_9/q9_chart_2_pbr_tiers_returns.svg",
    }

    sub_text = "\n".join(lines) + "\n"
    root_text = sub_text
    for k, v in sub_map.items():
        sub_text = sub_text.replace(k, v)
        root_text = root_text.replace(k, "2-natijalar/" + v)

    sub_md = os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md")
    root_md = os.path.join(_ROOT, "FINAL_PRESENTATION.md")
    os.makedirs(os.path.dirname(sub_md), exist_ok=True)
    with open(sub_md, "w", encoding="utf-8") as f:
        f.write(sub_text)
    with open(root_md, "w", encoding="utf-8") as f:
        f.write(root_text)

    os.makedirs(os.path.join(PKG_DIR, "2-natijalar"), exist_ok=True)
    shutil.copy2(sub_md, os.path.join(PKG_DIR, "2-natijalar", "FINAL_PRESENTATION.md"))
    shutil.copy2(root_md, os.path.join(PKG_DIR, "FINAL_PRESENTATION.md"))

    export_pdf(sub_md)
    push_to_github("Reset presentation cleanly with formulas, directions, chart summaries, Q9 Chart 2 only, and Client Summary")


if __name__ == "__main__":
    main()
