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

# Each entry: (matcher_in_formula, plain_md_items, html_chips_with_mathjax)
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
    # Match most specific first (longer needle first)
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


def clean_and_update_md(md_text: str) -> str:
    # Remove any old "> **Variables:** ..." lines
    lines_in = [ln for ln in md_text.splitlines() if not ln.lstrip().startswith("> **Variables:**")]
    out_lines = []
    for ln in lines_in:
        out_lines.append(ln)
        s = ln.strip()
        if s.startswith("$$") and s.endswith("$$") and len(s) > 4:
            md_items, _ = find_spec(s)
            if md_items:
                out_lines.append("")
                out_lines.append("> **Variables:** " + " | ".join(md_items))
    return "\n".join(out_lines) + "\n"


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

        # Skip plain "> **Variables:**" line because HTML renders the styled var-box cleanly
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
    html_tmp = os.path.join(_ROOT, "_temp_clean_math_labels.html")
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

    print("PDF toza va aniq yangilandi:")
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
            new_txt = clean_and_update_md(orig)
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
    push_to_github("Fix formula variable boxes with MathJax rendering and remove duplicate block")


if __name__ == "__main__":
    main()
