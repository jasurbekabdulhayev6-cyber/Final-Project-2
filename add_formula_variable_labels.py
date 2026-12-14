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

FORMULA_LEGENDS = [
    (
        "Rank Change",
        '<div class="var-box"><span class="var-title">Formula Variables:</span> '
        '<span class="var-chip v-blue">Rank Change_i</span> = rank shift (+ up / - down) &nbsp;|&nbsp; '
        '<span class="var-chip v-green">StartRank_i</span> = starting rank &nbsp;|&nbsp; '
        '<span class="var-chip v-purple">EndRank_i</span> = ending rank &nbsp;|&nbsp; '
        '<span class="var-chip v-amber">Share_i</span> = company market cap share &nbsp;|&nbsp; '
        '<span class="var-chip v-slate">MarketCap_i</span> = market capitalization</div>',
    ),
    (
        "\\bar{R}_{\\text{EW}}",
        '<div class="var-box"><span class="var-title">Formula Variables:</span> '
        '<span class="var-chip v-blue">\\bar{R}_{EW}</span> = equal-weighted average return &nbsp;|&nbsp; '
        '<span class="var-chip v-green">\\bar{R}_{VW}</span> = size-weighted average return &nbsp;|&nbsp; '
        '<span class="var-chip v-purple">R_i</span> = company return &nbsp;|&nbsp; '
        '<span class="var-chip v-amber">w_i</span> = size weight &nbsp;|&nbsp; '
        '<span class="var-chip v-slate">N</span> = total number of companies (167)</div>',
    ),
    (
        "\\log_{10}(\\text{Volume}_i)",
        '<div class="var-box"><span class="var-title">Formula Variables:</span> '
        '<span class="var-chip v-blue">\\log_{10}(Volume_i)</span> = log10 daily trading volume &nbsp;|&nbsp; '
        '<span class="var-chip v-green">\\log_{10}(MarketCap_i)</span> = log10 company size &nbsp;|&nbsp; '
        '<span class="var-chip v-purple">\\beta_0</span> = intercept &nbsp;|&nbsp; '
        '<span class="var-chip v-amber">\\beta_1</span> = slope (direction strength) &nbsp;|&nbsp; '
        '<span class="var-chip v-slate">\\varepsilon_i</span> = error term</div>',
    ),
    (
        "Spike Threshold",
        '<div class="var-box"><span class="var-title">Formula Variables:</span> '
        '<span class="var-chip v-blue">Spike Threshold</span> = sharp volume jump cutoff &nbsp;|&nbsp; '
        '<span class="var-chip v-green">\\mu_V</span> = average trading volume &nbsp;|&nbsp; '
        '<span class="var-chip v-amber">\\sigma_V</span> = trading volume spread (std dev)</div>',
    ),
    (
        "\\text{PE}_i = \\beta_0 + \\beta_1 \\text{ROE}_i",
        '<div class="var-box"><span class="var-title">Formula Variables:</span> '
        '<span class="var-chip v-blue">PE_i</span> = price-to-earnings valuation multiple &nbsp;|&nbsp; '
        '<span class="var-chip v-green">ROE_i</span> = return on equity (profit rate) &nbsp;|&nbsp; '
        '<span class="var-chip v-purple">\\beta_0</span> = intercept &nbsp;|&nbsp; '
        '<span class="var-chip v-amber">\\beta_1</span> = profitability slope &nbsp;|&nbsp; '
        '<span class="var-chip v-slate">\\varepsilon_i</span> = error term</div>',
    ),
    (
        "S_i = R_i \\times \\log_{10}(\\text{Volume}_i)",
        '<div class="var-box"><span class="var-title">Formula Variables:</span> '
        '<span class="var-chip v-blue">S_i</span> = reaction shock force &nbsp;|&nbsp; '
        '<span class="var-chip v-green">R_i</span> = stock return &nbsp;|&nbsp; '
        '<span class="var-chip v-purple">\\log_{10}(Volume_i)</span> = log10 trading volume &nbsp;|&nbsp; '
        '<span class="var-chip v-amber">CAR_i(-10, +10)</span> = 21-day cumulative return</div>',
    ),
    (
        "\\bar{S} = \\frac{1}{N}\\sum_{i=1}^{N} S_i",
        '<div class="var-box"><span class="var-title">Formula Variables:</span> '
        '<span class="var-chip v-blue">\\bar{S}</span> = average shock score &nbsp;|&nbsp; '
        '<span class="var-chip v-green">S_i</span> = company shock score &nbsp;|&nbsp; '
        '<span class="var-chip v-slate">N</span> = total number of companies (167)</div>',
    ),
    (
        "\\text{ROE}_i = \\alpha_0 + \\alpha_1 \\log_{10}(L_i)",
        '<div class="var-box"><span class="var-title">Formula Variables:</span> '
        '<span class="var-chip v-blue">ROE_i</span> = profit rate on equity &nbsp;|&nbsp; '
        '<span class="var-chip v-purple">Volatility_i</span> = daily price swing size &nbsp;|&nbsp; '
        '<span class="var-chip v-amber">\\log_{10}(L_i)</span> = log10 capital / debt weight &nbsp;|&nbsp; '
        '<span class="var-chip v-green">\\alpha_1, \\gamma_1</span> = slope coefficients</div>',
    ),
    (
        "\\text{PBR}_i = \\frac{\\text{Market Value}_i}{\\text{Book Value}_i}",
        '<div class="var-box"><span class="var-title">Formula Variables:</span> '
        '<span class="var-chip v-blue">PBR_i</span> = price-to-book ratio &nbsp;|&nbsp; '
        '<span class="var-chip v-green">Market Value_i</span> = stock market value &nbsp;|&nbsp; '
        '<span class="var-chip v-amber">Book Value_i</span> = accounting book value</div>',
    ),
]


def legend_for_math_block(math_str: str) -> str | None:
    for needle, box_html in FORMULA_LEGENDS:
        if needle in math_str:
            return box_html
    return None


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
            m_content = line.strip()
            out.append(f'<div class="math-block">{m_content}</div>')
            leg = legend_for_math_block(m_content)
            if leg:
                out.append(leg)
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
                leg = legend_for_math_block(m_content)
                if leg:
                    out.append(leg)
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


def append_legends_to_md_text(md_text: str) -> str:
    # Remove any previously appended variable lines right after $$ lines so it stays clean
    cleaned = re.sub(r"(\$\$[^\n]*\$\$)\n\n> \*\*Variables:\*\*[^\n]*", r"\1", md_text)
    out_lines = []
    for line in cleaned.splitlines():
        out_lines.append(line)
        s = line.strip()
        if s.startswith("$$") and s.endswith("$$") and len(s) > 4:
            for needle, _ in FORMULA_LEGENDS:
                if needle in s:
                    # Extract plain text chips for MD readability
                    chips_html = next(h for n, h in FORMULA_LEGENDS if n == needle)
                    parts = re.findall(r'<span class="var-chip [^"]+">([^<]+)</span>', chips_html)
                    if parts:
                        out_lines.append("")
                        out_lines.append("> **Variables:** " + " | ".join(parts))
                    break
    return "\n".join(out_lines) + "\n"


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
    padding: 8px 12px;
    margin: 4px 0 12px 0;
    font-size: 11.5pt;
    line-height: 1.65;
  }}
  .var-title {{
    font-weight: bold;
    color: #9a3412;
    font-size: 12pt;
    margin-right: 6px;
  }}
  .var-chip {{
    display: inline-block;
    padding: 2px 7px;
    margin: 2px 2px;
    border-radius: 4px;
    font-weight: 600;
    font-size: 11pt;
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
    html_tmp = os.path.join(_ROOT, "_temp_var_labels.html")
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


def main() -> None:
    targets = [
        os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md"),
        os.path.join(_ROOT, "FINAL_PRESENTATION.md"),
        os.path.join(PKG_DIR, "2-natijalar", "FINAL_PRESENTATION.md"),
        os.path.join(PKG_DIR, "FINAL_PRESENTATION.md"),
    ]
    updated_any = False
    for fp in targets:
        if os.path.exists(fp):
            with open(fp, encoding="utf-8") as f:
                orig = f.read()
            new_txt = append_legends_to_md_text(orig)
            with open(fp, "w", encoding="utf-8") as f:
                f.write(new_txt)
            updated_any = True

    if not updated_any:
        print("FINAL_PRESENTATION.md topilmadi.")
        sys.exit(1)

    primary_md = os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md")
    if not os.path.exists(primary_md):
        primary_md = os.path.join(_ROOT, "FINAL_PRESENTATION.md")

    export_pdf(primary_md)
    push_to_github("Add variable labels below each formula in FINAL_PRESENTATION and rebuild PDF")


if __name__ == "__main__":
    main()
