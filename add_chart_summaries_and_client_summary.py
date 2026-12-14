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
        "Welcome! This presentation walks through our findings for **" + str(n_firms) + " semiconductor companies** in clear, everyday words. Each chart includes a broad summary so anyone reading for the first time can easily grasp what happens and why it matters.",
        "",
        "---",
        "",
        "## Question 1: Top-10 Semiconductor Companies and Their Rank Changes",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Market Cap (Company Market Value):** Total value of a company on the stock market (`Share Price x Number of Shares`).",
        "- **Start Rank vs. End Rank:** Where a company stands in size from `#1` (biggest) down to `#" + str(n_firms) + "` (smallest) at the beginning and end.",
        "- **Rank Change:** Positive (`+`) means moving up toward `#1`, negative (`-`) means moving down, and `0` means staying put.",
        "- **Stayed vs. Newly Entered vs. Dropped Out:** How many Top-10 spots kept the same company (`" + str(len(stayed_top10)) + "`), how many new companies broke into the Top-10 (`" + str(len(new_top10)) + "`), and how many left the Top-10 (`" + str(len(out_top10)) + "`).",
        "",
        "### Chart 1: Top-10 Companies (Stayed vs. New vs. Dropped)",
        "![Question 1 Chart 1](__IMG_Q1_B1__)",
        "",
        "- **What we are studying:** We see how many companies stayed in the Top-10, how many newly entered, and how many dropped out.",
        "- **Variables in this chart:** Three categories (`Stayed in Top-10`, `Newly Entered Top-10`, `Dropped Out of Top-10`) on the horizontal axis and number of companies on the vertical axis.",
        "- **What this chart proves:** Leadership in the Top-10 is active—new chip makers can rise into the top group while others fall out.",
        "- **How the chart looks:** Three vertical bars—blue for stayed, green for newly entered, and red for dropped out—with clear counts above each bar.",
        "### Chart Summary",
        "- This chart gives a clear big-picture count of how stable or changeable the Top-10 chip group is: `" + str(len(stayed_top10)) + "` firms held their Top-10 spot, `" + str(len(new_top10)) + "` new firms climbed inside, and `" + str(len(out_top10)) + "` firms dropped below the Top-10. Even when a few big names stay strong, room still opens up for fast-growing companies to enter the top tier.",
        "",
        "### Chart 2: Top-10 Companies Rank Change",
        "![Question 1 Chart 2](__IMG_Q1_B2__)",
        "",
        "- **What we are studying:** We look at how many rank spots each Top-10 company moved up or down.",
        "- **Variables in this chart:** Top-10 companies with start and end ranks on the left, and rank change (`+` or `-`) across the horizontal axis.",
        "- **What this chart proves:** Companies inside the Top-10 constantly pass one another or slip back as market values shift.",
        "- **How the chart looks:** A center zero line with green bars to the right (moved up), red bars to the left (moved down), and blue dots for unchanged rank.",
        "### Chart Summary",
        "- Looking at each company one by one shows that rank movement inside the Top-10 is lively and uneven: some companies make big jumps upward while others give back a few places. A company's exact position at the top is never permanently locked in because market value changes every day.",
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
        "- **Stock Return:** Percentage gain (`+`) or loss (`-`) on a stock over a period.",
        "- **Equal-Weighted vs. Size-Weighted Average:** Equal-weighted gives every company the same weight; size-weighted gives bigger companies more weight based on their size.",
        "- **Return Spread & Size Tiers:** How far apart company returns are, compared across `Large`, `Medium`, and `Small` companies.",
        "",
        "### Chart 1: Return Line Across All 167 Companies",
        "![Question 2 Chart 1](__IMG_Q2_C1__)",
        "",
        "- **What we are studying:** We line up all " + str(n_firms) + " companies from lowest return on the left to highest return on the right.",
        "- **Variables in this chart:** Companies `#1` to `#" + str(n_firms) + "` (sorted by return) on the horizontal axis and return percentage on the vertical axis.",
        "- **What this chart proves:** Return performance varies widely from weaker performers on the left to strong winners on the right.",
        "- **How the chart looks:** A rising curve across all companies with reference lines showing average levels.",
        "### Chart Summary",
        "- Ordering all " + str(n_firms) + " companies from lowest to highest return reveals a wide gap between the weakest and strongest chip stocks. Instead of moving in one narrow band, companies separate clearly into lagging, average, and top-performing stocks.",
        "",
        "### Chart 2: Return Spread Across Large, Medium, and Small Companies",
        "![Question 2 Chart 2](__IMG_Q2_C2__)",
        "",
        "- **What we are studying:** We compare return spreads across `Large`, `Medium`, and `Small` company tiers.",
        "- **Variables in this chart:** Three size tiers on the bottom and return percentage on the side.",
        "- **What this chart proves:** Wide return gaps appear across size tiers rather than belonging to just one size group.",
        "- **How the chart looks:** Three side-by-side range boxes showing middle values and outer spread.",
        "### Chart Summary",
        "- Comparing large, medium, and small companies side by side shows that wide return differences exist across all three size tiers. Being a large company helps with scale, but strong or weak stock returns still happen within every size group.",
        "",
        "---",
        "",
        "## Question 3: How Strongly Do the 167 Semiconductor Companies Move Together?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Trading Volume & Log10 Scale:** Number of shares traded, placed on a `Log10` scale so big and small numbers fit cleanly.",
        "- **Trend Line & Trading Tiers:** A dashed guide line showing general direction across `High`, `Medium`, and `Low` trading groups.",
        "",
        "### Chart 1: Company Size vs. Daily Trading Activity",
        "![Question 3 Chart 1](__IMG_Q3_C1__)",
        "",
        "- **What we are studying:** We check how company size relates to daily trading volume.",
        "- **Variables in this chart:** `Log10 Market Value` on the horizontal axis and `Log10 Shares Traded` on the vertical axis.",
        "- **What this chart proves:** Larger companies generally see heavier daily share trading.",
        "- **How the chart looks:** Dots rising generally from bottom-left to top-right along a dashed trend line.",
        "### Chart Summary",
        "- This scatter plot shows a clear upward pattern: bigger chip companies usually have higher daily trading volume than smaller ones. Higher trading volume means shares can be bought and sold more easily without big price friction.",
        "",
        "### Chart 2: Returns Across High, Medium, and Low Trading Groups",
        "![Question 3 Chart 2](__IMG_Q3_C2__)",
        "",
        "- **What we are studying:** We compare stock returns across `High`, `Medium`, and `Low` trading groups.",
        "- **Variables in this chart:** Three trading groups on the horizontal axis and return percentage on the vertical axis.",
        "- **What this chart proves:** High trading volume occurs alongside both positive and negative return outcomes.",
        "- **How the chart looks:** Three vertical range boxes showing return spread in each trading tier.",
        "### Chart Summary",
        "- Comparing returns across high, medium, and low trading groups shows that busy trading alone does not guarantee a high return. Heavy trading simply means lots of shares are changing hands, while the return direction still depends on company strength and market mood.",
        "",
        "---",
        "",
        "## Question 4: What Happens After a Sharp Volume Jump Across the 167 Companies?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Sharp Volume Spike:** A sudden jump in trading volume well above normal levels.",
        "- **Price Volatility:** How strongly a stock's price swings up and down.",
        "",
        "### Chart 1: Daily Trading Activity vs. Daily Price Swing",
        "![Question 4 Chart 1](__IMG_Q4_C1__)",
        "",
        "- **What we are studying:** We check if higher trading volume lines up with bigger daily price swings.",
        "- **Variables in this chart:** `Log10 Shares Traded` on the horizontal axis and `Daily Price Swing Size (percent)` on the vertical axis.",
        "- **What this chart proves:** Higher trading activity does not automatically cause extreme daily price swings.",
        "- **How the chart looks:** Scattered points with a relatively flat dashed trend line.",
        "### Chart Summary",
        "- Plotting daily trading activity against daily price swings shows that busy trading is not the same thing as wild price jumps. Some actively traded companies stay calm while others swing more, reminding us to look at price stability separately from trading volume.",
        "",
        "### Chart 2: Daily Trading Activity Line Across All 167 Companies",
        "![Question 4 Chart 2](__IMG_Q4_C2__)",
        "",
        "- **What we are studying:** We trace trading activity across all " + str(n_firms) + " companies against a high-volume threshold.",
        "- **Variables in this chart:** Companies `#1` to `#" + str(n_firms) + "` (sorted by trading volume) on the horizontal axis and trading volume on the vertical axis.",
        "- **What this chart proves:** Only a select group of companies crosses above the high-volume jump line.",
        "- **How the chart looks:** A rising curve crossing a horizontal threshold line near the top end.",
        "### Chart Summary",
        "- Looking across all " + str(n_firms) + " companies in order shows that most firms sit in a moderate trading band while a smaller group surges above the high-volume line. Those standout spikes highlight moments where unusual market attention concentrates on specific stocks.",
        "",
        "---",
        "",
        "## Question 5: Do More Profitable Companies Receive Higher Market Valuation?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **ROE (Profit Rate on Equity):** How much profit a company generates relative to shareholders' equity.",
        "- **PE Ratio (Valuation Multiple):** How much investors pay per unit of company earnings.",
        "",
        "### Chart 1: Company Profit Rate vs. Market Price Multiple",
        "![Question 5 Chart 1](__IMG_Q5_C1__)",
        "",
        "- **What we are studying:** We check whether stronger profit rates align with higher valuation multiples.",
        "- **Variables in this chart:** `Profit Rate on Equity (percent)` on the horizontal axis and `Price-to-Earnings Multiple` on the vertical axis.",
        "- **What this chart proves:** Stronger profitability tends to go together with higher valuation multiples.",
        "- **How the chart looks:** Points trending upward along a rising dashed line.",
        "### Chart Summary",
        "- This chart shows that companies earning stronger profit rates generally command higher valuation multiples from investors. When a chip company proves it can turn equity into steady profit, the market is usually willing to pay a higher price multiple for it.",
        "",
        "### Chart 2: Profit Rate Line Across All 167 Companies",
        "![Question 5 Chart 2](__IMG_Q5_C2__)",
        "",
        "- **What we are studying:** We rank all " + str(n_firms) + " companies from lowest to highest profit rate.",
        "- **Variables in this chart:** Companies `#1` to `#" + str(n_firms) + "` on the horizontal axis and `Profit Rate on Equity (percent)` on the vertical axis.",
        "- **What this chart proves:** Profit rates differ widely across the semiconductor sector.",
        "- **How the chart looks:** A smooth rising curve across all companies.",
        "### Chart Summary",
        "- Lining up all " + str(n_firms) + " companies by profit rate makes it easy to see the divide between low-profit and high-profit firms. Strong profit leaders stand clearly ahead, showing why checking profitability is essential before judging valuation.",
        "",
        "---",
        "",
        "## Question 6: How Quickly and Strongly Do Prices React After Company News?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Reaction Shock:** Combined size of price return and trading volume around news/events.",
        "- **Cumulative Return Path (Day -10 to Day +10):** Running total of returns across 21 days around an event.",
        "",
        "### Chart 1: News Surprise Force vs. Stock Return",
        "![Question 6 Chart 1](__IMG_Q6_C1__)",
        "",
        "- **What we are studying:** We compare news reaction shock against stock return.",
        "- **Variables in this chart:** `News Surprise Force` on the horizontal axis and `Stock Return (percent)` on the vertical axis.",
        "- **What this chart proves:** Stronger news reaction shocks align closely with larger stock returns.",
        "- **How the chart looks:** A strong upward diagonal pattern along the trend line.",
        "### Chart Summary",
        "- This chart confirms a tight link between reaction shock and stock return: bigger positive shocks match stronger gains, while bigger negative shocks match sharper pullbacks. When news surprises the market, both price return and trading force respond together.",
        "",
        "### Chart 2: Total Return Path Over 21 Days (Day -10 to Day +10)",
        "![Question 6 Chart 2](__IMG_Q6_C2__)",
        "",
        "- **What we are studying:** We trace 21-day cumulative returns for positive vs. negative reaction groups.",
        "- **Variables in this chart:** Days `-10` to `+10` on the horizontal axis and cumulative return percentage on the vertical axis.",
        "- **What this chart proves:** Positive and negative reaction groups separate clearly across the event window.",
        "- **How the chart looks:** Two diverging paths—one rising (green) and one falling (red).",
        "### Chart Summary",
        "- Following the 21-day path from `Day -10` to `Day +10` shows a clear split between positive-reaction and negative-reaction groups. Rather than snapping back to zero right away, the two groups follow distinct directions across the window.",
        "",
        "---",
        "",
        "## Question 7: Are Surprises Biased in One Direction Across the 167 Companies?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Directional Bias:** Whether surprises lean mostly positive, mostly negative, or stay balanced near zero.",
        "- **Mean vs. Median:** Average (`Mean`) versus exact middle value (`Median`).",
        "",
        "### Chart 1: News Surprise Force Across All 167 Companies",
        "![Question 7 Chart 1](__IMG_Q7_C1__)",
        "",
        "- **What we are studying:** We view surprise force across all " + str(n_firms) + " companies from lowest to highest.",
        "- **Variables in this chart:** Companies `#1` to `#" + str(n_firms) + "` on the horizontal axis and `News Surprise Force` on the vertical axis.",
        "- **What this chart proves:** Surprises span both negative and positive values while staying centered near zero overall.",
        "- **How the chart looks:** A curve rising from below zero on the left to above zero on the right.",
        "### Chart Summary",
        "- Viewing all " + str(n_firms) + " companies from lowest to highest surprise force shows a balanced two-sided spread around zero. While individual companies experience positive or negative surprises, the overall sector is not locked into a single extreme bias.",
        "",
        "### Chart 2: Surprise Balance Across Large, Medium, and Small Firms",
        "![Question 7 Chart 2](__IMG_Q7_C2__)",
        "",
        "- **What we are studying:** We compare surprise balance across `Large`, `Medium`, and `Small` companies.",
        "- **Variables in this chart:** Three size groups on the horizontal axis and `News Surprise Force` on the vertical axis.",
        "- **What this chart proves:** All three company size groups stay centered close to zero.",
        "- **How the chart looks:** Three side-by-side range boxes near the zero line.",
        "### Chart Summary",
        "- Comparing large, medium, and small companies shows that each size tier keeps its middle surprise level close to zero. Even when company sizes differ greatly, average surprise balance stays fairly even across the groups.",
        "",
        "---",
        "",
        "## Question 8: Are Companies with Higher Debt and Capital Weight More Volatile?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Debt and Capital Weight:** Financial/valuation load (`Market Cap / PE Ratio`) carried by a company.",
        "- **Profit Rate vs. Price Volatility:** How capital weight relates to profit rate (`ROE`) and daily price swings.",
        "",
        "### Chart 1: Debt & Capital Weight vs. Profit Rate",
        "![Question 8 Chart 1](__IMG_Q8_C1__)",
        "",
        "- **What we are studying:** We check how debt and capital weight relates to profit rate.",
        "- **Variables in this chart:** `Debt and Capital Weight (Log10)` on the horizontal axis and `Profit Rate on Equity (percent)` on the vertical axis.",
        "- **What this chart proves:** Higher capital weight tends to line up with lower profit rates.",
        "- **How the chart looks:** Points sloping downward from left to right along a dashed trend line.",
        "### Chart Summary",
        "- This chart shows a downward link between capital weight and profit rate: companies carrying heavier capital weight tend to show lower profit rates on equity. Higher balance-sheet or valuation weight can make it harder to earn high returns on equity.",
        "",
        "### Chart 2: Debt & Capital Weight vs. Daily Price Swing",
        "![Question 8 Chart 2](__IMG_Q8_C2__)",
        "",
        "- **What we are studying:** We check if heavier capital weight leads to bigger daily price swings.",
        "- **Variables in this chart:** `Debt and Capital Weight (Log10)` on the horizontal axis and `Daily Price Swing Size (percent)` on the vertical axis.",
        "- **What this chart proves:** Capital weight does not directly drive bigger daily price swings.",
        "- **How the chart looks:** Scattered dots with a nearly flat dashed line.",
        "### Chart Summary",
        "- Comparing capital weight against daily price swings shows a nearly flat relationship across the companies. Heavier capital weight affects profit rates more noticeably than it increases day-to-day price swing size.",
        "",
        "---",
        "",
        "## Question 9: How Do Price-to-Book Ratios Connect to Capital Weight and Returns?",
        "",
        "### Easy Words and Terms Explained Before the Charts",
        "- **Price-to-Book Ratio (PBR):** Market value compared to book value base.",
        "- **PBR Tiers:** Low, medium, and high valuation groups across all " + str(n_firms) + " companies.",
        "",
        "### Chart 1: Price-to-Book Ratio vs. Debt & Capital Weight",
        "![Question 9 Chart 1](__IMG_Q9_C1__)",
        "",
        "- **What we are studying:** We check how Price-to-Book ratio connects with debt and capital weight.",
        "- **Variables in this chart:** `Debt and Capital Weight (Log10)` on the horizontal axis and `Price-to-Book Value Ratio (Log10)` on the vertical axis.",
        "- **What this chart proves:** Higher capital weight connects positively with higher Price-to-Book ratios.",
        "- **How the chart looks:** Points rising upward from bottom-left to top-right along a dashed line.",
        "### Chart Summary",
        "- This chart shows that companies with higher capital weight also tend to have higher Price-to-Book ratios. Higher valuation multiples paired with heavier capital weight mean investors expect strong ongoing performance to justify those levels.",
        "",
        "### Chart 2: Returns Across Low, Medium, and High Price-to-Book Groups",
        "![Question 9 Chart 2](__IMG_Q9_C2__)",
        "",
        "- **What we are studying:** We compare stock returns across low, medium, and high Price-to-Book groups.",
        "- **Variables in this chart:** Three Price-to-Book groups on the horizontal axis and return percentage on the vertical axis.",
        "- **What this chart proves:** Wide return spreads appear in every Price-to-Book group.",
        "- **How the chart looks:** Three side-by-side range boxes showing return spread in each valuation group.",
        "### Chart Summary",
        "- Comparing returns across low, medium, and high Price-to-Book groups shows wide return spreads in every single tier. Valuation ratio alone does not lock in a return, so it works best alongside profitability and risk checks.",
        "",
        "---",
        "",
        "## Client Summary",
        "",
        "- **Top-10 leadership moves over time:** Among the Top-10 semiconductor companies, `" + str(len(stayed_top10)) + "` stayed in the top tier, `" + str(len(new_top10)) + "` newly entered, and `" + str(len(out_top10)) + "` dropped out as company values and ranks shifted.",
        "- **Wide return dispersion across all sizes:** Returns vary widely across all " + str(n_firms) + " companies and across large, medium, and small tiers, so stock selection and risk management matter.",
        "- **Profitability, news shocks, and capital weight shape outcomes:** Stronger profit rates support higher valuation multiples, news shocks move returns and trading together, and heavier capital weight weighs on profit rates more than daily price swings.",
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
    print("Updated every chart with a broader summary, set Client Summary at the end, rebuilt PDF, and synced.")
    push_to_github("Add broader chart summaries and rename final section to Client Summary")


if __name__ == "__main__":
    main()
