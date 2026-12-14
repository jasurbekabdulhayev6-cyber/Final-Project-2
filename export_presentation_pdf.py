import base64
import html
import os
import re
import shutil
import subprocess
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
PKG_DIR = os.path.join(os.path.expanduser("~"), "Desktop", "Final_Project_Package")

MD_CANDIDATES = [
    os.path.join(PKG_DIR, "2-natijalar", "FINAL_PRESENTATION.md"),
    os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md"),
    os.path.join(_ROOT, "FINAL_PRESENTATION.md"),
]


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
    # Protect inline math $...$ first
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
    table_buf: list[str] = []

    def close_lists():
        nonlocal in_ul, in_blockquote
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_blockquote:
            out.append("</blockquote>")
            in_blockquote = False

    def flush_table():
        nonlocal table_buf
        if not table_buf:
            return
        rows = [r.strip().strip("|").split("|") for r in table_buf]
        out.append("<table>")
        for r_idx, cols in enumerate(rows):
            if r_idx == 1 and all(set(c.strip()) <= {"-", ":"} for c in cols):
                continue
            tag = "th" if r_idx == 0 else "td"
            out.append("<tr>" + "".join(f"<{tag}>{inline_format(c.strip())}</{tag}>" for c in cols) + "</tr>")
        out.append("</table>")
        table_buf = []

    for raw_line in lines:
        line = raw_line.rstrip()

        # Display math $$ ... $$
        if line.strip().startswith("$$") and line.strip().endswith("$$") and len(line.strip()) > 4:
            close_lists()
            flush_table()
            out.append(f'<div class="math-block">{line.strip()}</div>')
            continue
        if line.strip() == "$$":
            close_lists()
            flush_table()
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

        # Table rows
        if line.strip().startswith("|") and line.strip().endswith("|"):
            close_lists()
            table_buf.append(line)
            continue
        else:
            flush_table()

        if not line.strip():
            close_lists()
            continue

        if line.strip() == "---":
            close_lists()
            out.append("<hr/>")
            continue

        # Image ![alt](path)
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", line.strip())
        if m_img:
            close_lists()
            alt = html.escape(m_img.group(1))
            src = embed_svg_as_data_uri(m_img.group(2), base_dir)
            out.append(f'<div class="chart-box"><img src="{src}" alt="{alt}"/></div>')
            continue

        # Headings
        if line.startswith("# "):
            close_lists()
            out.append(f"<h1>{inline_format(line[2:])}</h1>")
            continue
        if line.startswith("## "):
            close_lists()
            out.append(f'<h2 class="section-break">{inline_format(line[3:])}</h2>')
            continue
        if line.startswith("### "):
            close_lists()
            out.append(f"<h3>{inline_format(line[4:])}</h3>")
            continue

        # Blockquote
        if line.startswith("> "):
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if not in_blockquote:
                out.append("<blockquote>")
                in_blockquote = True
            out.append(f"<p>{inline_format(line[2:])}</p>")
            continue

        # Bullet list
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
    flush_table()
    return "\n".join(out)


def main() -> None:
    md_path = next((p for p in MD_CANDIDATES if os.path.exists(p)), None)
    if not md_path:
        print("FINAL_PRESENTATION.md topilmadi!")
        sys.exit(1)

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
    line-height: 1.5;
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
    overflow-x: auto;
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
  table {{ width: 100%; border-collapse: collapse; margin: 10px 0; font-size: 10pt; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 6px 8px; text-align: left; }}
  th {{ background: #f1f5f9; font-weight: bold; }}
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
    if not browser:
        print("Edge yoki Chrome brauzeri topilmadi!")
        sys.exit(1)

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

    print("TAYYOR! PDF muvaffaqiyatli yaratildi:")
    print("  1)", pdf_out_pkg)
    print("  2)", pdf_out_nat)
    print("  3)", pdf_out_root)


if __name__ == "__main__":
    main()
