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

FORMULA_SPECS = [
    (
        "Rank Change",
        [
            "Rank Change_i = rank shift (+ up / - down)",
            "StartRank_i = starting rank",
            "EndRank_i = ending rank",
            "Share_i = company market cap share",
            "MarketCap_i = market capitalization",
        ],
        [
            ("v-blue", r"$\text{Rank Change}_i$", "rank shift (+ up / - down)"),
            ("v-green", r"$\text{StartRank}_i$", "starting rank"),
            ("v-purple", r"$\text{EndRank}_i$", "ending rank"),
            ("v-amber", r"$\text{Share}_i$", "market cap share"),
            ("v-slate", r"$\text{MarketCap}_i$", "market capitalization"),
        ],
    ),
    (
        r"\bar{R}_{\text{EW}}",
        [
            "R_EW_bar = equal-weighted average return",
            "R_VW_bar = size-weighted average return",
            "R_i = company return",
            "w_i = size weight",
            "N = number of companies (167)",
        ],
        [
            ("v-blue", r"$\bar{R}_{\text{EW}}$", "equal-weighted average return"),
            ("v-green", r"$\bar{R}_{\text{VW}}$", "size-weighted average return"),
            ("v-purple", r"$R_i$", "company return"),
            ("v-amber", r"$w_i$", "size weight"),
            ("v-slate", r"$N$", "number of companies (167)"),
        ],
    ),
    (
        r"\log_{10}(\text{Volume}_i)",
        [
            "log10(Volume_i) = log10 daily trading volume",
            "log10(MarketCap_i) = log10 company size",
            "beta_0 = intercept",
            "beta_1 = slope",
            "epsilon_i = error term",
        ],
        [
            ("v-blue", r"$\log_{10}(\text{Volume}_i)$", "log10 daily trading volume"),
            ("v-green", r"$\log_{10}(\text{MarketCap}_i)$", "log10 company size"),
            ("v-purple", r"$\beta_0$", "intercept"),
            ("v-amber", r"$\beta_1$", "slope"),
            ("v-slate", r"$\varepsilon_i$", "error term"),
        ],
    ),
    (
        "Spike Threshold",
        [
            "Spike Threshold = sharp volume jump cutoff",
            "mu_V = average trading volume",
            "sigma_V = trading volume spread",
        ],
        [
            ("v-blue", r"$\text{Spike Threshold}$", "sharp volume jump cutoff"),
            ("v-green", r"$\mu_V$", "average trading volume"),
            ("v-amber", r"$\sigma_V$", "trading volume spread"),
        ],
    ),
    (
        r"\text{PE}_i = \beta_0 + \beta_1 \text{ROE}_i",
        [
            "PE_i = price-to-earnings multiple",
            "ROE_i = return on equity (profit rate)",
            "beta_0 = intercept",
            "beta_1 = profitability slope",
            "epsilon_i = error term",
        ],
        [
            ("v-blue", r"$\text{PE}_i$", "price-to-earnings multiple"),
            ("v-green", r"$\text{ROE}_i$", "return on equity (profit rate)"),
            ("v-purple", r"$\beta_0$", "intercept"),
            ("v-amber", r"$\beta_1$", "profitability slope"),
            ("v-slate", r"$\varepsilon_i$", "error term"),
        ],
    ),
    (
        r"S_i = R_i \times \log_{10}(\text{Volume}_i)",
        [
            "S_i = reaction shock force",
            "R_i = stock return",
            "log10(Volume_i) = log10 trading volume",
            "CAR_i(-10, +10) = 21-day cumulative return",
        ],
        [
            ("v-blue", r"$S_i$", "reaction shock force"),
            ("v-green", r"$R_i$", "stock return"),
            ("v-purple", r"$\log_{10}(\text{Volume}_i)$", "log10 trading volume"),
            ("v-amber", r"$\text{CAR}_i(-10, +10)$", "21-day cumulative return"),
        ],
    ),
    (
        r"\bar{S} = \frac{1}{N}\sum_{i=1}^{N} S_i",
        [
            "S_bar = average shock score",
            "S_i = company shock score",
            "N = number of companies (167)",
        ],
        [
            ("v-blue", r"$\bar{S}$", "average shock score"),
            ("v-green", r"$S_i$", "company shock score"),
            ("v-slate", r"$N$", "number of companies (167)"),
        ],
    ),
    (
        r"\text{ROE}_i = \alpha_0 + \alpha_1 \log_{10}(L_i)",
        [
            "ROE_i = profit rate on equity",
            "Volatility_i = daily price swing size",
            "log10(L_i) = log10 capital / debt weight",
            "alpha_1, gamma_1 = slope coefficients",
        ],
        [
            ("v-blue", r"$\text{ROE}_i$", "profit rate on equity"),
            ("v-purple", r"$\text{Volatility}_i$", "daily price swing size"),
            ("v-amber", r"$\log_{10}(L_i)$", "log10 capital / debt weight"),
            ("v-green", r"$\alpha_1, \gamma_1$", "slope coefficients"),
        ],
    ),
    (
        r"\text{PBR}_i = \frac{\text{Market Value}_i}{\text{Book Value}_i}",
        [
            "PBR_i = price-to-book ratio",
            "Market Value_i = stock market value",
            "Book Value_i = accounting book value",
        ],
        [
            ("v-blue", r"$\text{PBR}_i$", "price-to-book ratio"),
            ("v-green", r"$\text{Market Value}_i$", "stock market value"),
            ("v-amber", r"$\text{Book Value}_i$", "accounting book value"),
        ],
    ),
]


def find_spec(math_str: str):
    for needle, md_items, chips in sorted(FORMULA_SPECS, key=lambda t: len(t[0]), reverse=True):
        if needle in math_str:
            return md_items, chips
    return None, None


def render_var_box_html(chips) -> str:
    parts = []
    for css_cls, tex_sym, desc in chips:
        parts.append(
            f'<span class="var-chip {css_cls}">{tex_sym}</span>'
            f'<span class="var-eq"> = {html.escape(desc)}</span>'
        )
    return (
        '<div class="var-box">'
        '<span class="var-title">Variables:</span> '
        + '<span class="var-sep"> &bull; </span>'.join(parts)
        + "</div>"
    )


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

        if line.lstrip().startswith("> **Variables:**"):
            continue

        if line.strip().startswith("$$") and line.strip().endswith("$$") and len(line.strip()) > 4:
            close_blocks()
            m_content = line.strip()
            out.append(f'<div class="math-block">{m_content}</div>')
            _, chips = find_spec(m_content)
            if chips:
                out.append(render_var_box_html(chips))
            continue

        if line.strip() == "$$":
            close_blocks()
            if not in_math_block:
                in_math_block = True
                math_buf = []
            else:
                in_math_block = False
                m_content = "$$\n" + "\n".join(math_buf) + "\n$$"
                out.append(f'<div class="math-block">{m_content}</div>')
                _, chips = find_spec(m_content)
                if chips:
                    out.append(render_var_box_html(chips))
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
    padding: 10px 14px;
    margin: 10px 0 6px 0;
    border-radius: 6px;
    text-align: center;
    font-size: 12pt;
  }}
  .var-box {{
    background: #fefce8;
    border: 1px solid #facc15;
    border-left: 5px solid #ea580c;
    border-radius: 6px;
    padding: 9px 13px;
    margin: 4px 0 14px 0;
    font-size: 11.5pt;
    line-height: 1.75;
  }}
  .var-title {{
    font-weight: 700;
    color: #9a3412;
    font-size: 12pt;
    margin-right: 4px;
  }}
  .var-chip {{
    display: inline-block;
    padding: 1px 6px;
    border-radius: 4px;
    font-weight: 600;
  }}
  .var-eq {{
    color: #1f2937;
    font-size: 11pt;
  }}
  .var-sep {{
    color: #9ca3af;
    font-weight: 700;
  }}
  .v-blue {{ background: #dbeafe; color: #1d4ed8; }}
  .v-green {{ background: #dcfce7; color: #15803d; }}
  .v-purple {{ background: #f3e8ff; color: #7e22ce; }}
  .v-amber {{ background: #ffedd5; color: #c2410c; }}
  .v-slate {{ background: #e2e8f0; color: #1e293b; }}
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
    html_tmp = os.path.join(_ROOT, "_temp_complete_guide.html")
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

    print("PDF yangilandi va saqlandi:")
    print("  1)", desktop_pdf)
    print("  2)", pkg_pdf)


def build_full_md() -> str:
    lines = [
        "# FINAL PRESENTATION: QUESTIONS 1 TO 9",
        "",
        "Clear, plain-language guide to our 167 semiconductor companies across Questions 1 to 9, keeping the existing calculation formulas and adding simple explanations, chart variable names, and broad summaries under every chart.",
        "",
        "---",
        "",
        "## Question 1: Top-10 Semiconductor Companies and Their Rank Changes",
        "",
        "### Simple Explanation & Direction",
        "- **Market Cap:** Total value of a company's shares on the stock market; bigger market cap means larger size.",
        "- **Start Rank vs. End Rank:** Where a company stands from `#1` (biggest) down to `#167` (smallest) at the start and end.",
        "- **Rank Change:** Positive (`+`) means moving up toward `#1`, negative (`-`) means moving down, and `0` means staying put.",
        "- **Direction:** Track Top-10 companies, see how many stayed, newly entered, or dropped out, and see how their ranks shifted.",
        "",
        "$$\\text{Rank Change}_i = \\text{StartRank}_i - \\text{EndRank}_i, \\qquad \\text{Share}_i = \\frac{\\text{MarketCap}_i}{\\sum_{j=1}^{167} \\text{MarketCap}_j}$$",
        "",
        "### Chart 1: Top-10 Companies (Stayed vs. New vs. Dropped)",
        "![Question 1 Chart 1](__IMG_Q1_B1__)",
        "- **What we are studying:** How many Top-10 spots stayed with the same companies, how many new companies entered Top-10, and how many dropped out.",
        "- **Chart Variables:** Horizontal axis = `Stayed in Top-10`, `Newly Entered Top-10`, `Dropped Out of Top-10` (membership status); Vertical axis = `Number of Companies` (count out of 10).",
        "- **How the chart looks:** Three vertical bars side by side (blue for stayed, green for newly entered, red for dropped out) with counts shown above each bar.",
        "### Chart Summary",
        "- Shows how much Top-10 leadership rotated over time: some top firms kept their place, while new companies broke into the Top-10 and others dropped below it.",
        "",
        "### Chart 2: Top-10 Companies Rank Change",
        "![Question 1 Chart 2](__IMG_Q1_B2__)",
        "- **What we are studying:** How many rank spots each Top-10 company moved up or down.",
        "- **Chart Variables:** Vertical axis = `Top-10 Company Name, Start Rank & End Rank`; Horizontal axis = `Rank Change` (number of spots moved up `+` or down `-`).",
        "- **How the chart looks:** A center zero line with green bars extending right for upward movers, red bars extending left for downward movers, and blue dots for unchanged rank.",
        "### Chart Summary",
        "- Shows that companies inside the Top-10 actively shift up or down in rank as market values change.",
        "",
        "---",
        "",
        "## Question 2: Return Differences Across All 167 Companies",
        "",
        "### Simple Explanation & Direction",
        "- **Stock Return:** Percentage gain (`+`) or loss (`-`) on a stock.",
        "- **Equal-Weighted vs. Size-Weighted Average:** Equal-weighted gives every company an equal share; size-weighted gives bigger companies more weight.",
        "- **Direction:** Compare equal-weighted and size-weighted returns and see return spread across size tiers.",
        "",
        "$$\\bar{R}_{\\text{EW}} = \\frac{1}{N}\\sum_{i=1}^{N} R_i, \\qquad \\bar{R}_{\\text{VW}} = \\sum_{i=1}^{N} w_i R_i$$",
        "",
        "### Chart 1: Return Line Across All 167 Companies",
        "![Question 2 Chart 1](__IMG_Q2_C1__)",
        "- **What we are studying:** How returns line up across all 167 companies from lowest to highest.",
        "- **Chart Variables:** Horizontal axis = `Companies #1 to #167` (ordered from lowest to highest return); Vertical axis = `Company Return (%)`.",
        "- **How the chart looks:** A smooth curve rising from left to right across all 167 companies alongside reference average lines.",
        "### Chart Summary",
        "- Shows a clear gap between lower-return and higher-return chip companies across the full 167-company sector.",
        "",
        "### Chart 2: Return Spread Across Large, Medium, and Small Companies",
        "![Question 2 Chart 2](__IMG_Q2_C2__)",
        "- **What we are studying:** Whether return differences are wide or narrow in large, medium, and small companies.",
        "- **Chart Variables:** Horizontal axis = `Size Tiers` (`Large Companies`, `Medium Companies`, `Small Companies`); Vertical axis = `Company Return (%)`.",
        "- **How the chart looks:** Three side-by-side range boxes showing the middle return line, middle spread box, and outer spread across each size group.",
        "### Chart Summary",
        "- Shows that return differences appear across all company size tiers rather than belonging to just one size group.",
        "",
        "---",
        "",
        "## Question 3: Co-Movement, Size, and Trading Volume",
        "",
        "### Simple Explanation & Direction",
        "- **Trading Volume & Log10 Scale:** Daily shares traded, shown on a `Log10` scale so big and small numbers fit clearly.",
        "- **Direction:** Check how company size relates to trading volume and compare returns across trading groups.",
        "",
        "$$\\log_{10}(\\text{Volume}_i) = \\beta_0 + \\beta_1 \\log_{10}(\\text{MarketCap}_i) + \\varepsilon_i$$",
        "",
        "### Chart 1: Company Size vs. Daily Trading Activity",
        "![Question 3 Chart 1](__IMG_Q3_C1__)",
        "- **What we are studying:** Whether bigger companies also have higher daily trading volume.",
        "- **Chart Variables:** Horizontal axis = `Log10 Market Cap` (company size); Vertical axis = `Log10 Daily Trading Volume` (daily shares traded).",
        "- **How the chart looks:** Dots rising generally from bottom-left to top-right along a dashed trend line.",
        "### Chart Summary",
        "- Larger companies generally have higher daily trading volume and smoother trading activity.",
        "",
        "### Chart 2: Returns Across High, Medium, and Low Trading Groups",
        "![Question 3 Chart 2](__IMG_Q3_C2__)",
        "- **What we are studying:** How returns compare across high, medium, and low trading volume groups.",
        "- **Chart Variables:** Horizontal axis = `Trading Volume Tiers` (`High`, `Medium`, `Low`); Vertical axis = `Company Return (%)`.",
        "- **How the chart looks:** Three vertical range boxes placed side by side showing middle levels and return spread in each group.",
        "### Chart Summary",
        "- Active trading happens across companies with varied returns, so busy trading alone does not fix the return direction.",
        "",
        "---",
        "",
        "## Question 4: Sharp Volume Jumps and Volatility",
        "",
        "### Simple Explanation & Direction",
        "- **Sharp Volume Jump & Price Swing:** A sudden jump in trading volume compared with daily price swing size (volatility).",
        "- **Direction:** Look at trading volume jumps and check how trading activity relates to price swings.",
        "",
        "$$\\text{Spike Threshold} = \\mu_V + 1.5\\sigma_V$$",
        "",
        "### Chart 1: Daily Trading Activity vs. Daily Price Swing",
        "![Question 4 Chart 1](__IMG_Q4_C1__)",
        "- **What we are studying:** Whether higher daily trading volume brings bigger daily price swings.",
        "- **Chart Variables:** Horizontal axis = `Log10 Daily Trading Volume`; Vertical axis = `Daily Price Volatility (%)` (daily price swing size).",
        "- **How the chart looks:** Dots spread across the plot with a relatively flat dashed trend line.",
        "### Chart Summary",
        "- Higher trading volume does not automatically mean bigger daily price swings.",
        "",
        "### Chart 2: Daily Trading Activity Line Across All 167 Companies",
        "![Question 4 Chart 2](__IMG_Q4_C2__)",
        "- **What we are studying:** How trading volume rises across all 167 companies relative to the sharp jump line.",
        "- **Chart Variables:** Horizontal axis = `Companies #1 to #167` (ordered from lowest to highest trading volume); Vertical axis = `Log10 Daily Trading Volume` (with jump threshold line).",
        "- **How the chart looks:** A rising curve across all 167 firms that crosses a horizontal jump threshold line near the top end.",
        "### Chart Summary",
        "- Most firms sit below the jump line while a smaller group stands out with high trading bursts.",
        "",
        "---",
        "",
        "## Question 5: Profitability (ROE) and Valuation",
        "",
        "### Simple Explanation & Direction",
        "- **ROE & PE Ratio:** `ROE` is profit rate on equity; `PE` is how much investors pay relative to earnings.",
        "- **Direction:** See how profitability (`ROE`) relates to market valuation (`PE`).",
        "",
        "$$\\text{PE}_i = \\beta_0 + \\beta_1 \\text{ROE}_i + \\varepsilon_i$$",
        "",
        "### Chart 1: Company Profit Rate vs. Market Price Multiple",
        "![Question 5 Chart 1](__IMG_Q5_C1__)",
        "- **What we are studying:** Whether stronger profit rates (`ROE`) go together with higher price multiples (`PE`).",
        "- **Chart Variables:** Horizontal axis = `ROE (%)` (profit rate on equity); Vertical axis = `PE Ratio` (valuation multiple).",
        "- **How the chart looks:** Dots sloping upward from left to right along a rising dashed trend line.",
        "### Chart Summary",
        "- Stronger profitability generally aligns with higher valuation multiples.",
        "",
        "### Chart 2: Profit Rate Line Across All 167 Companies",
        "![Question 5 Chart 2](__IMG_Q5_C2__)",
        "- **What we are studying:** How profit rates (`ROE`) compare across all 167 companies from lowest to highest.",
        "- **Chart Variables:** Horizontal axis = `Companies #1 to #167` (ordered from lowest to highest ROE); Vertical axis = `ROE (%)`.",
        "- **How the chart looks:** A continuous curve rising from left to right across all 167 companies.",
        "### Chart Summary",
        "- Shows a clear difference in profit rate between top-earning and lower-earning companies.",
        "",
        "---",
        "",
        "## Question 6: News Reaction and 21-Day Return Path",
        "",
        "### Simple Explanation & Direction",
        "- **Reaction Shock & 21-Day Path:** Combined strength of return and trading volume (`Shock`), and total return over 21 days (`-10` to `+10`).",
        "- **Direction:** Trace how surprise reaction relates to stock return and how returns move across 21 days (`-10` to `+10`).",
        "",
        "$$S_i = R_i \\times \\log_{10}(\\text{Volume}_i), \\qquad \\text{CAR}_i(-10, +10) = \\sum_{t=-10}^{+10} R_{i,t}$$",
        "",
        "### Chart 1: News Surprise Force vs. Stock Return",
        "![Question 6 Chart 1](__IMG_Q6_C1__)",
        "- **What we are studying:** How closely reaction shock aligns with stock return.",
        "- **Chart Variables:** Horizontal axis = `Reaction Shock Score` ($S_i$); Vertical axis = `Stock Return (%)` ($R_i$).",
        "- **How the chart looks:** Points forming an upward diagonal pattern along the dashed trend line.",
        "### Chart Summary",
        "- Stronger positive or negative reaction shocks match stronger return moves.",
        "",
        "### Chart 2: Total Return Path Over 21 Days (Day -10 to Day +10)",
        "![Question 6 Chart 2](__IMG_Q6_C2__)",
        "- **What we are studying:** How total accumulated return moves from `Day -10` to `Day +10` for positive vs. negative reaction groups.",
        "- **Chart Variables:** Horizontal axis = `Event Window Days (-10 to +10)`; Vertical axis = `Cumulative Return (%)`.",
        "- **How the chart looks:** Two lines starting near zero and separating—one trending upward and one trending downward.",
        "### Chart Summary",
        "- Positive and negative reaction groups separate clearly across the 21-day window.",
        "",
        "---",
        "",
        "## Question 7: Surprise Balance Across All 167 Companies",
        "",
        "### Simple Explanation & Direction",
        "- **Surprise Balance:** Whether surprise scores lean mostly positive, mostly negative, or stay balanced around zero.",
        "- **Direction:** Check whether surprises lean one way or stay balanced around zero.",
        "",
        "$$\\bar{S} = \\frac{1}{N}\\sum_{i=1}^{N} S_i$$",
        "",
        "### Chart 1: News Surprise Force Across All 167 Companies",
        "![Question 7 Chart 1](__IMG_Q7_C1__)",
        "- **What we are studying:** Surprise scores across all 167 companies from lowest to highest.",
        "- **Chart Variables:** Horizontal axis = `Companies #1 to #167` (ordered from lowest to highest surprise score); Vertical axis = `Reaction Shock Score` ($S_i$).",
        "- **How the chart looks:** A curve rising from negative values on the left, crossing zero, and reaching positive values on the right.",
        "### Chart Summary",
        "- Surprises cover both negative and positive sides and stay balanced near zero overall.",
        "",
        "---",
        "",
        "## Question 8: Capital Weight, Profit Rate, and Price Swings",
        "",
        "### Simple Explanation & Direction",
        "- **Capital Weight:** Financial and valuation load (`L_i`) compared with profit rate (`ROE`) and daily price swings.",
        "- **Direction:** Check how capital weight relates to profit rate (`ROE`) and daily price swings.",
        "",
        "$$\\text{ROE}_i = \\alpha_0 + \\alpha_1 \\log_{10}(L_i) + u_i, \\qquad \\text{Volatility}_i = \\gamma_0 + \\gamma_1 \\log_{10}(L_i) + v_i$$",
        "",
        "### Chart 1: Debt & Capital Weight vs. Profit Rate",
        "![Question 8 Chart 1](__IMG_Q8_C1__)",
        "- **What we are studying:** How capital weight relates to profit rate (`ROE`).",
        "- **Chart Variables:** Horizontal axis = `Log10 Capital Load` ($\\log_{10}(L_i)$); Vertical axis = `ROE (%)` (profit rate on equity).",
        "- **How the chart looks:** Dots sloping downward from left to right along a falling dashed line.",
        "### Chart Summary",
        "- Heavier capital weight tends to line up with lower profit rates.",
        "",
        "### Chart 2: Debt & Capital Weight vs. Daily Price Swing",
        "![Question 8 Chart 2](__IMG_Q8_C2__)",
        "- **What we are studying:** How capital weight relates to daily price swing size.",
        "- **Chart Variables:** Horizontal axis = `Log10 Capital Load` ($\\log_{10}(L_i)$); Vertical axis = `Daily Price Volatility (%)`.",
        "- **How the chart looks:** Scattered dots with a nearly flat dashed trend line.",
        "### Chart Summary",
        "- Capital weight has a much smaller link to daily price swings than to profit rate.",
        "",
        "---",
        "",
        "## Question 9: Price-to-Book Ratio (PBR) and Return Groups",
        "",
        "### Simple Explanation & Direction",
        "- **Price-to-Book Ratio (PBR):** Market value compared with book value across low, medium, and high PBR groups.",
        "- **Direction:** Look at how returns compare across low, medium, and high Price-to-Book groups.",
        "",
        "$$\\text{PBR}_i = \\frac{\\text{Market Value}_i}{\\text{Book Value}_i}$$",
        "",
        "### Chart 2: Returns Across Low, Medium, and High Price-to-Book Groups",
        "![Question 9 Chart 2](__IMG_Q9_C2__)",
        "- **What we are studying:** How returns compare across low, medium, and high Price-to-Book groups.",
        "- **Chart Variables:** Horizontal axis = `PBR Groups` (`Low`, `Medium`, `High`); Vertical axis = `Company Return (%)`.",
        "- **How the chart looks:** Three side-by-side range boxes showing middle return and spread in each PBR group.",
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

    out_lines = []
    for ln in lines:
        out_lines.append(ln)
        s = ln.strip()
        if s.startswith("$$") and s.endswith("$$") and len(s) > 4:
            md_items, _ = find_spec(s)
            if md_items:
                out_lines.append("")
                out_lines.append("> **Variables:** " + " | ".join(md_items))

    return "\n".join(out_lines) + "\n"


def main() -> None:
    base_md = build_full_md()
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

    sub_text = base_md
    root_text = base_md
    for k, v in sub_map.items():
        sub_text = sub_text.replace(k, v)
        root_text = root_text.replace(k, "2-natijalar/" + v)

    targets = [
        (os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md"), sub_text),
        (os.path.join(_ROOT, "FINAL_PRESENTATION.md"), root_text),
        (os.path.join(PKG_DIR, "2-natijalar", "FINAL_PRESENTATION.md"), sub_text),
        (os.path.join(PKG_DIR, "FINAL_PRESENTATION.md"), root_text),
    ]
    for fp, content in targets:
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, "w", encoding="utf-8") as f:
            f.write(content)

    primary_md = os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md")
    export_pdf(primary_md)
    push_to_github("Restore simple explanations, chart variables, and summaries while keeping formulas intact")


if __name__ == "__main__":
    main()
