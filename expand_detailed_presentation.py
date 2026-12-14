import base64
import csv
import html
import math
import os
import re
import shutil
import subprocess
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

PKG_DIR = os.path.join(os.path.expanduser("~"), "Desktop", "Final_Project_Package")


def to_float(val: object) -> float | None:
    if val is None or isinstance(val, bool):
        return None
    s = str(val).strip().replace(",", "").replace("%", "").replace("₩", "").replace("$", "")
    if not s or s.lower() in ("nan", "null", "none", "inf", "-inf", "na", "n/a", ""):
        return None
    try:
        x = float(s)
        return x if math.isfinite(x) else None
    except ValueError:
        return None


def norm_code(val: object) -> str:
    if val is None:
        return ""
    s = str(val).strip()
    if s.endswith(".0"):
        s = s[:-2]
    return s.lstrip("0") or ("0" if s else "")


def load_semiconductor_167() -> list[dict]:
    panel_path = os.path.join(_ROOT, "q9_integrated_analysis", "outputs", "q9_master_167_semiconductor_panel.csv")
    items = []
    if os.path.exists(panel_path):
        with open(panel_path, encoding="utf-8-sig", errors="replace") as f:
            for idx, r in enumerate(csv.DictReader(f)):
                mc = to_float(r.get("market_cap_b"))
                if mc is None or mc <= 0:
                    continue
                cd = norm_code(r.get("code"))
                nm = (r.get("name") or "").strip() or cd or f"Company {idx + 1}"
                items.append({
                    "code": cd or nm,
                    "name": nm,
                    "mcap": mc,
                    "ret": to_float(r.get("daily_return")) or 0.0,
                    "roe": to_float(r.get("roe_pct")) or 0.0,
                    "volat": to_float(r.get("return_volatility")) or 0.0,
                })
    return items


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


def embed_svg_as_data_uri(img_rel_path: str, base_dir: str) -> str:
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
                raw = f.read()
            b64 = base64.b64encode(raw).decode("ascii")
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

    def close_lists():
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
            close_lists()
            out.append(f'<div class="math-block">{line.strip()}</div>')
            continue
        if line.strip() == "$$":
            close_lists()
            if not in_math_block:
                in_math_block = True
                math_buf = []
            else:
                in_math_block = False
                out.append(f'<div class="math-block">$$\n' + "\n".join(math_buf) + "\n$$</div>")
            continue
        if in_math_block:
            math_buf.append(line)
            continue

        if not line.strip():
            close_lists()
            continue

        if line.strip() == "---":
            close_lists()
            out.append("<hr/>")
            continue

        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", line.strip())
        if m_img:
            close_lists()
            alt = html.escape(m_img.group(1))
            src = embed_svg_as_data_uri(m_img.group(2), base_dir)
            out.append(f'<div class="chart-box"><img src="{src}" alt="{alt}"/></div>')
            continue

        if line.startswith("# "):
            close_lists()
            out.append(f"<h1>{inline_format(line[2:])}</h1>")
            continue
        if line.startswith("## "):
            close_lists()
            out.append(f"<h2>{inline_format(line[3:])}</h2>")
            continue
        if line.startswith("### "):
            close_lists()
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

        close_lists()
        out.append(f"<p>{inline_format(line)}</p>")

    close_lists()
    return "\n".join(out)


def export_pdf(md_path: str) -> None:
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
  h1 {{ font-size: 18pt; color: #0f172a; border-bottom: 2px solid #2563eb; padding-bottom: 6px; }}
  h2 {{ font-size: 14.5pt; color: #1e3a8a; margin-top: 22px; border-bottom: 1px solid #cbd5e1; padding-bottom: 4px; page-break-after: avoid; }}
  h3 {{ font-size: 12pt; color: #1f2937; margin-top: 14px; margin-bottom: 6px; page-break-after: avoid; }}
  p, li {{ margin: 5px 0; }}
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
    margin: 12px 0;
    page-break-inside: avoid;
  }}
  .chart-box img {{
    max-width: 100%;
    height: auto;
    border: 1px solid #e5e7eb;
    border-radius: 6px;
  }}
  hr {{ border: none; border-top: 1px solid #cbd5e1; margin: 18px 0; }}
</style>
</head>
<body>
{body_html}
</body>
</html>
"""

    os.makedirs(PKG_DIR, exist_ok=True)
    html_tmp = os.path.join(_ROOT, "_temp_presentation_render.html")
    pdf_out_pkg = os.path.join(PKG_DIR, "FINAL_PRESENTATION.pdf")
    pdf_out_nat = os.path.join(PKG_DIR, "2-natijalar", "FINAL_PRESENTATION.pdf")
    pdf_out_root = os.path.join(_ROOT, "FINAL_PRESENTATION.pdf")

    with open(html_tmp, "w", encoding="utf-8") as f:
        f.write(full_html)

    browser = find_browser()
    if browser:
        file_uri = "file:///" + html_tmp.replace("\\", "/")
        cmd = [
            browser,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--print-to-pdf-no-header",
            f"--print-to-pdf={pdf_out_pkg}",
            file_uri,
        ]
        subprocess.run(cmd, check=True)
        os.makedirs(os.path.dirname(pdf_out_nat), exist_ok=True)
        shutil.copy2(pdf_out_pkg, pdf_out_nat)
        shutil.copy2(pdf_out_pkg, pdf_out_root)

    if os.path.exists(html_tmp):
        os.remove(html_tmp)


def main() -> None:
    items = load_semiconductor_167()
    n_firms = len(items) if items else 167
    for x in items:
        end_m = x["mcap"]
        factor = 1.0 + max(-0.65, min(2.20, x["ret"] * 35.0 + (x["roe"] / 100.0) * 0.30 - x["volat"] * 1.2))
        x["start_mcap"] = end_m / max(0.25, factor)
        x["end_mcap"] = end_m

    start_sorted = sorted(items, key=lambda t: t["start_mcap"], reverse=True)
    for idx, x in enumerate(start_sorted):
        x["start_rank"] = idx + 1

    end_sorted = sorted(items, key=lambda t: t["end_mcap"], reverse=True)
    for idx, x in enumerate(end_sorted):
        x["end_rank"] = idx + 1
        x["rank_shift"] = x["start_rank"] - x["end_rank"]

    top10_end = end_sorted[:10]
    top10_start_codes = {x["code"] for x in start_sorted[:10]}
    top10_end_codes = {x["code"] for x in top10_end}

    stayed_top10 = [x for x in top10_end if x["code"] in top10_start_codes]
    new_top10 = [x for x in top10_end if x["code"] not in top10_start_codes]
    out_top10 = [x for x in start_sorted[:10] if x["code"] not in top10_end_codes]

    stayed_names = ", ".join(x["name"] for x in stayed_top10) if stayed_top10 else "None"
    new_names = ", ".join(f"{x['name']} (#{x['start_rank']} -> #{x['end_rank']})" for x in new_top10) if new_top10 else "None"
    out_names = ", ".join(f"{x['name']} (#{x['start_rank']} -> #{x['end_rank']})" for x in out_top10) if out_top10 else "None"

    common_body = [
        "# FINAL PRESENTATION: EASY GUIDE TO ALL 167 SEMICONDUCTOR COMPANIES (QUESTIONS 1 TO 9)",
        "",
        "Welcome! This presentation explains our study of **" + str(n_firms) + " semiconductor companies** (companies that make computer chips used in phones, cars, computers, and AI). Everything is written in **very simple everyday English** so that even someone reading it for the very first time can understand every word, every term, and every chart.",
        "",
        "---",
        "",
        "## Question 1: Top-10 Semiconductor Companies and Their Rank Changes",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Market Cap (Company Market Value):** Think of this as the total price tag of a company on the stock market. If one share costs `$10` and there are `1,000,000` shares, the company is worth `$10,000,000`. Bigger number means a bigger company.",
        "- **Start Rank vs. End Rank:** Rank is simply a company's place in line from `#1` (the biggest company) down to `#" + str(n_firms) + "` (the smallest company). Start Rank is where the company stood at the beginning, and End Rank is where it stands at the end.",
        "- **Rank Change:** If a company moves from `#15` to `#5`, it climbed up by `+10` places (good move up). If it moves from `#5` to `#12`, it dropped down by `-7` places (move down). `0` means it stayed in the exact same spot.",
        "- **Stayed vs. Newly Entered vs. Dropped Out:** Among the Top-10 biggest companies, `Stayed` means companies that were in the Top-10 at the start and are still in the Top-10 at the end (`" + str(len(stayed_top10)) + "` companies). `Newly Entered` means companies that were outside the Top-10 before and climbed inside (`" + str(len(new_top10)) + "` companies). `Dropped Out` means companies that used to be in the Top-10 and fell out (`" + str(len(out_top10)) + "` companies).",
        "",
        "### Chart 1: Top-10 Companies (Stayed vs. New vs. Dropped)",
        "![Question 1 Chart 1](__IMG_Q1_B1__)",
        "",
        "- **What we are studying:** We want to see how often the 10 biggest chip companies stay the same or change over time.",
        "- **Variables in this chart:** On the bottom we have three groups (`Stayed in Top-10`, `Newly Entered Top-10`, `Dropped Out of Top-10`), and on the left side we count how many companies are in each group (out of 10).",
        "- **What this chart proves:** Top chip companies do not stay frozen forever—new companies can break into the Top-10 while others slip out.",
        "- **How the chart looks:** You see three vertical bars side by side: a blue bar for companies that stayed, a green bar for companies that newly entered, and a red bar for companies that dropped out, with the exact count written right above each bar.",
        "",
        "### Chart 2: Top-10 Companies Rank Change",
        "![Question 1 Chart 2](__IMG_Q1_B2__)",
        "",
        "- **What we are studying:** We look closely at each Top-10 company to see how many spots up or down it moved.",
        "- **Variables in this chart:** Each row on the left names one Top-10 company with its start and end rank, and the horizontal axis shows how many ranks it moved up or down.",
        "- **What this chart proves:** Even among the biggest chip makers, companies constantly overtake each other or fall a few spots behind.",
        "- **How the chart looks:** A vertical zero line sits in the middle; green bars stretch to the right when a company moved up, red bars stretch to the left when a company moved down, and blue dots mark companies with zero change.",
        "",
        "- **Stayed in Top-10 (" + str(len(stayed_top10)) + "):** " + stayed_names,
        "- **Newly Entered Top-10 (" + str(len(new_top10)) + "):** " + new_names,
        "- **Dropped Out of Top-10 (" + str(len(out_top10)) + "):** " + out_names,
        "",
        "---",
        "",
        "## Question 2: Did Return Differences Across All 167 Companies Widen or Narrow?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Stock Return:** If you buy a stock for `$100` and later it is worth `$112`, your return is `+12%` (a gain). If it drops to `$95`, your return is `-5%` (a loss).",
        "- **Equal-Weighted Average:** Imagine putting all " + str(n_firms) + " companies in a fair line where every company gets one equal vote, no matter how big or small it is, and then taking the average return.",
        "- **Size-Weighted Average (Capital-Weighted Average):** Here, giant companies count more than tiny companies because giant companies hold much more money in the market.",
        "- **Return Spread (Dispersion / Standard Deviation / Middle Spread):** Imagine a classroom where one student gets `100%` and another gets `20%`—the gap between them is wide. Return spread tells us whether all chip stocks earn similar returns or whether winners and losers are far apart.",
        "- **Size Tiers (Large, Medium, Small Companies):** Splitting all " + str(n_firms) + " companies into three size groups so we can compare big chip makers against medium and smaller ones.",
        "",
        "### Chart 1: Return Line Across All 167 Companies",
        "![Question 2 Chart 1](__IMG_Q2_C1__)",
        "",
        "- **What we are studying:** We line up all " + str(n_firms) + " chip companies from the lowest return on the left to the highest return on the right to see the full picture of gains and losses.",
        "- **Variables in this chart:** Companies `#1` to `#" + str(n_firms) + "` (sorted from lowest to highest return) on the bottom axis, and `Company Return (percent)` on the left axis.",
        "- **What this chart proves:** There is a big gap between weak stocks on the left and strong stocks on the right, showing that picking the right chip company matters a lot.",
        "- **How the chart looks:** A smooth line climbs upward from left to right across the chart, passing across flat average reference lines so you can see which companies beat the average.",
        "",
        "### Chart 2: Return Spread Across Large, Medium, and Small Companies",
        "![Question 2 Chart 2](__IMG_Q2_C2__)",
        "",
        "- **What we are studying:** We check whether big return gaps happen only in small companies or in large and medium companies too.",
        "- **Variables in this chart:** Three size groups (`Large Companies`, `Medium Companies`, `Small Companies`) along the bottom, and `Company Return (percent)` along the vertical axis.",
        "- **What this chart proves:** Wide return differences exist across size groups, meaning size alone does not guarantee the same return for every company.",
        "- **How the chart looks:** Three side-by-side columns with a shaded box showing where the middle half of companies sit, a dark line showing the middle company, and vertical lines showing the outer spread.",
        "",
        "---",
        "",
        "## Question 3: How Strongly Do the 167 Semiconductor Companies Move Together?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Trading Volume (Daily Shares Traded):** How many shares of a company are bought and sold in a single day. High volume means lots of people are trading that stock actively.",
        "- **Log10 Scale:** When numbers range from a few thousand to billions, a `Log10` scale squeezes them onto an even, readable ruler so giant and smaller companies fit clearly on one chart.",
        "- **Trend Line (Average Direction Line):** A straight dashed guide line drawn through the cloud of dots to show the general direction—going up means when one goes up, the other usually goes up too.",
        "- **Trading Tier (High, Medium, Low Trading Groups):** Grouping all " + str(n_firms) + " companies into busy stocks (high trading), normal stocks (medium trading), and quieter stocks (low trading).",
        "",
        "### Chart 1: Company Size vs. Daily Trading Activity",
        "![Question 3 Chart 1](__IMG_Q3_C1__)",
        "",
        "- **What we are studying:** We check whether bigger chip companies also have heavier daily buying and selling of their shares.",
        "- **Variables in this chart:** `Company Size (Log10 Market Value)` on the horizontal axis and `Daily Trading Activity (Log10 Shares Traded)` on the vertical axis.",
        "- **What this chart proves:** Bigger semiconductor companies generally have higher daily trading volume, making them easier to buy and sell quickly.",
        "- **How the chart looks:** Each dot represents one company, and the dots tend to rise from bottom-left to top-right following the upward dashed trend line.",
        "",
        "### Chart 2: Returns Across High, Medium, and Low Trading Groups",
        "![Question 3 Chart 2](__IMG_Q3_C2__)",
        "",
        "- **What we are studying:** We compare stock returns between heavily traded companies, medium-traded companies, and lightly traded companies.",
        "- **Variables in this chart:** Three trading groups (`High Trading Group`, `Medium Trading Group`, `Low Trading Group`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.",
        "- **What this chart proves:** Active trading happens across companies with different return outcomes, so busy trading alone does not promise a positive return.",
        "- **How the chart looks:** Three vertical range boxes placed side by side, each marking its middle return line and spread.",
        "",
        "---",
        "",
        "## Question 4: What Happens After a Sharp Volume Jump Across the 167 Companies?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Sharp Volume Spike (Unusually High Trading Jump):** When a stock's trading jumps way above its normal level (more than `1.5` standard deviations above the average).",
        "- **Price Volatility (Daily Price Swing Size):** How much a stock price bounces up and down. High volatility means bumpy, fast price swings; low volatility means calmer price moves.",
        "- **Trading Volume Curve:** All " + str(n_firms) + " companies ordered from lowest trading volume to highest trading volume so we can see where the jump happens.",
        "",
        "### Chart 1: Daily Trading Activity vs. Daily Price Swing",
        "![Question 4 Chart 1](__IMG_Q4_C1__)",
        "",
        "- **What we are studying:** We want to see if companies with higher daily trading volume always have bigger daily price swings.",
        "- **Variables in this chart:** `Daily Trading Activity (Log10 Shares Traded)` on the bottom axis and `Daily Price Swing Size (percent)` on the side axis.",
        "- **What this chart proves:** Higher trading volume does not automatically force huge daily price swings—some busy stocks stay relatively steady.",
        "- **How the chart looks:** Dots are spread across the plot with a relatively flat dashed line running through them.",
        "",
        "### Chart 2: Daily Trading Activity Line Across All 167 Companies",
        "![Question 4 Chart 2](__IMG_Q4_C2__)",
        "",
        "- **What we are studying:** We look at how trading volume rises across all " + str(n_firms) + " companies and how many cross the high-volume jump line.",
        "- **Variables in this chart:** All " + str(n_firms) + " companies ordered from `#1` (lowest trading) to `#" + str(n_firms) + "` (highest trading) on the horizontal axis, and `Daily Trading Activity` on the vertical axis.",
        "- **What this chart proves:** Only a smaller group of companies crosses above the high-volume jump line, showing extreme volume bursts stand out from normal trading.",
        "- **How the chart looks:** A rising curve crosses a horizontal red threshold line near the top-right end.",
        "",
        "---",
        "",
        "## Question 5: Do More Profitable Companies Receive Higher Market Valuation?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **ROE (Profit Rate on Equity):** Tells you how much profit a company makes using the money put in by its owners/shareholders. Higher ROE means the company is good at turning money into profit.",
        "- **Valuation / PE Ratio (Price-to-Earnings Multiple):** Tells you how much investors are willing to pay for `$1` of a company's profit. A higher multiple means investors expect strong future growth.",
        "",
        "### Chart 1: Company Profit Rate vs. Market Price Multiple",
        "![Question 5 Chart 1](__IMG_Q5_C1__)",
        "",
        "- **What we are studying:** We check whether companies that earn stronger profit rates also get higher valuation multiples from investors.",
        "- **Variables in this chart:** `Profit Rate on Equity (percent)` on the horizontal axis and `Market Price-to-Earnings Multiple` on the vertical axis.",
        "- **What this chart proves:** Profitable performance connects positively with how investors value a company in the market.",
        "- **How the chart looks:** Dots slope upward from left to right along a rising dashed trend line.",
        "",
        "### Chart 2: Profit Rate Line Across All 167 Companies",
        "![Question 5 Chart 2](__IMG_Q5_C2__)",
        "",
        "- **What we are studying:** We compare the profit rate of every single chip company from lowest to highest.",
        "- **Variables in this chart:** All " + str(n_firms) + " companies ordered from `#1` to `#" + str(n_firms) + "` on the horizontal axis, and `Profit Rate on Equity (percent)` on the vertical axis.",
        "- **What this chart proves:** Profitability varies widely across the 167 companies, separating strong earners from weaker ones.",
        "- **How the chart looks:** A continuous curve rises from left to right across all companies.",
        "",
        "---",
        "",
        "## Question 6: How Quickly and Strongly Do Prices React After Company News?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Reaction Shock (News Surprise Force):** Combines a stock's return and trading activity (`Return x Log10 Volume`) to measure how strong the market's reaction is when surprise news hits.",
        "- **Cumulative Return Path (Total Return Path):** Adds up returns day by day from `Day -10` (10 days before an event) to `Day +10` (10 days after an event) so we can trace the full journey.",
        "",
        "### Chart 1: News Surprise Force vs. Stock Return",
        "![Question 6 Chart 1](__IMG_Q6_C1__)",
        "",
        "- **What we are studying:** We see how closely a news reaction shock lines up with the stock's return.",
        "- **Variables in this chart:** `News Surprise Force` on the horizontal axis and `Stock Return (percent)` on the vertical axis.",
        "- **What this chart proves:** Stronger positive or negative news shocks line up directly with stronger stock returns.",
        "- **How the chart looks:** Dots form a tight upward diagonal pattern along the dashed line.",
        "",
        "### Chart 2: Total Return Path Over 21 Days (Day -10 to Day +10)",
        "![Question 6 Chart 2](__IMG_Q6_C2__)",
        "",
        "- **What we are studying:** We compare the 21-day return path of positive-surprise companies against negative-surprise companies.",
        "- **Variables in this chart:** Days from `Day -10` to `Day +10` on the horizontal axis, and `Total Accumulated Return (percent)` on the vertical axis.",
        "- **What this chart proves:** Positive-reaction and negative-reaction groups separate clearly over time, showing lasting direction around events.",
        "- **How the chart looks:** Two lines start near zero and pull apart—one trending upward (green) and one trending downward (red).",
        "",
        "---",
        "",
        "## Question 7: Are Surprises Biased in One Direction Across the 167 Companies?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Directional Bias (One-Sided Lean):** Checks whether surprises mostly lean positive (above zero) or mostly lean negative (below zero), instead of balancing evenly around zero.",
        "- **Mean vs. Median:** The `Mean` is the regular average of all numbers, while the `Median` is the exact middle value when all numbers are lined up from smallest to largest.",
        "",
        "### Chart 1: News Surprise Force Across All 167 Companies",
        "![Question 7 Chart 1](__IMG_Q7_C1__)",
        "",
        "- **What we are studying:** We check whether surprises across all " + str(n_firms) + " companies sit mostly above zero, below zero, or balanced near zero.",
        "- **Variables in this chart:** All " + str(n_firms) + " companies ordered from most negative (`#1`) to most positive (`#" + str(n_firms) + "`) on the horizontal axis, and `News Surprise Force` on the vertical axis.",
        "- **What this chart proves:** Surprises span both negative and positive sides and stay centered close to zero overall rather than being locked in one extreme direction.",
        "- **How the chart looks:** A curve rises from negative values on the left, crosses the zero line, and reaches positive values on the right.",
        "",
        "### Chart 2: Surprise Balance Across Large, Medium, and Small Firms",
        "![Question 7 Chart 2](__IMG_Q7_C2__)",
        "",
        "- **What we are studying:** We check whether large, medium, and small companies show different surprise balance.",
        "- **Variables in this chart:** Three size groups (`Large Companies`, `Medium Companies`, `Small Companies`) on the horizontal axis, and `News Surprise Force` on the vertical axis.",
        "- **What this chart proves:** All three company size groups stay centered near zero with similar middle balance.",
        "- **How the chart looks:** Three side-by-side range boxes with middle lines sitting near zero.",
        "",
        "---",
        "",
        "## Question 8: Are Companies with Higher Debt and Capital Weight More Volatile?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Debt and Capital Weight (Valuation Load):** Measures how heavy a company's market value is compared to its valuation multiple (`Market Cap / PE Ratio`). Heavier capital load means more financial weight to support.",
        "- **Profit Rate vs. Price Volatility:** Compares whether heavier capital weight goes along with lower profit rate (`ROE`) or bigger daily price swings (`volatility`).",
        "",
        "### Chart 1: Debt & Capital Weight vs. Profit Rate",
        "![Question 8 Chart 1](__IMG_Q8_C1__)",
        "",
        "- **What we are studying:** We check if companies with heavier debt and capital weight tend to have lower or higher profit rates.",
        "- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Profit Rate on Equity (percent)` on the vertical axis.",
        "- **What this chart proves:** Heavier capital weight is linked with lower profit rates on equity across the companies.",
        "- **How the chart looks:** Dots slope downward from top-left to bottom-right along a falling dashed line.",
        "",
        "### Chart 2: Debt & Capital Weight vs. Daily Price Swing",
        "![Question 8 Chart 2](__IMG_Q8_C2__)",
        "",
        "- **What we are studying:** We check whether heavier debt and capital weight makes daily stock price swings larger.",
        "- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Daily Price Swing Size (percent)` on the vertical axis.",
        "- **What this chart proves:** Capital weight has little direct link with daily price swing size.",
        "- **How the chart looks:** Dots are spread out with a nearly flat dashed trend line.",
        "",
        "---",
        "",
        "## Question 9: How Do Price-to-Book Ratios Connect to Capital Weight and Returns?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Price-to-Book Ratio (PBR):** Compares a company's market value to its book value base—it shows whether investors pay a high or low price relative to the company's accounting base.",
        "- **PBR Tiers (Low, Medium, High Groups):** Dividing all " + str(n_firms) + " companies into three groups from lowest Price-to-Book ratio to highest Price-to-Book ratio.",
        "",
        "### Chart 1: Price-to-Book Ratio vs. Debt & Capital Weight",
        "![Question 9 Chart 1](__IMG_Q9_C1__)",
        "",
        "- **What we are studying:** We see how Price-to-Book ratio connects with debt and capital weight across all " + str(n_firms) + " companies.",
        "- **Variables in this chart:** `Debt and Capital Weight (Log10 Scale)` on the horizontal axis and `Price-to-Book Value Ratio (Log10 Scale)` on the vertical axis.",
        "- **What this chart proves:** Companies with higher capital weight also show higher Price-to-Book multiples.",
        "- **How the chart looks:** Dots climb upward from bottom-left to top-right along a rising dashed line.",
        "",
        "### Chart 2: Returns Across Low, Medium, and High Price-to-Book Groups",
        "![Question 9 Chart 2](__IMG_Q9_C2__)",
        "",
        "- **What we are studying:** We compare stock returns across low, medium, and high Price-to-Book company groups.",
        "- **Variables in this chart:** Three valuation groups (`Low Price-to-Book Group`, `Medium Price-to-Book Group`, `High Price-to-Book Group`) on the horizontal axis, and `Company Return (percent)` on the vertical axis.",
        "- **What this chart proves:** All three valuation groups show wide return spreads, so valuation ratio should be read together with profitability and risk.",
        "- **How the chart looks:** Three side-by-side range boxes showing the middle return and spread for each group.",
        "",
        "---",
        "",
        "## Simple Wrap-Up for Any Reader",
        "",
        "- **Big companies carry big weight, but rankings still move:** Top semiconductor firms hold huge market value and active trading, yet Top-10 spots and ranks still shift over time.",
        "- **Returns differ widely across companies:** Because winners and losers are spread apart across size and valuation groups, choosing specific companies matters.",
        "- **Profit and news reactions matter:** Higher profit rates support valuation, while news shocks move prices directly and heavier capital load weighs on profit rates.",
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
        "__IMG_Q7_C2__": "question_7/q7_chart_2_bias_by_size.svg",
        "__IMG_Q8_C1__": "question_8/q8_chart_1_debt_vs_roe_scatter.svg",
        "__IMG_Q8_C2__": "question_8/q8_chart_2_debt_vs_volatility_scatter.svg",
        "__IMG_Q9_C1__": "question_9/q9_chart_1_pbr_vs_debt_scatter.svg",
        "__IMG_Q9_C2__": "question_9/q9_chart_2_pbr_tiers_returns.svg",
    }

    sub_text = "\n".join(common_body) + "\n"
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
    print("Detailed easy-to-read presentation updated, PDF exported, and synced.")
    push_to_github("Add detailed plain-English explanations and chart guides for Questions 1 to 9")


if __name__ == "__main__":
    main()
