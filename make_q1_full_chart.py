import os

os.makedirs("q1_market_cap/outputs", exist_ok=True)

svg = """<svg xmlns="http://www.w3.org/2000/svg" width="840" height="440">
  <rect width="100%" height="100%" fill="#ffffff"/>
  <text x="50" y="38" font-size="17" font-weight="bold" fill="#111">Q1: Top-30 Turnover (17 Retained, 13 New, 13 Exited) &amp; Semiconductors</text>
  <text x="50" y="62" font-size="12" fill="#555">Period: 2024-03-27 to 2026-09-02 | Total rows: 2,403,074</text>

  <text x="50" y="115" font-size="13" fill="#222">Top-30 Retained (17)</text>
  <rect x="260" y="95" width="340" height="28" fill="#2b5c8f" rx="4"/>
  <text x="612" y="114" font-size="13" font-weight="bold" fill="#222">17</text>

  <text x="50" y="160" font-size="13" fill="#222">Top-30 Newcomers (13)</text>
  <rect x="260" y="140" width="260" height="28" fill="#1b9e77" rx="4"/>
  <text x="532" y="159" font-size="13" font-weight="bold" fill="#222">13</text>

  <text x="50" y="205" font-size="13" fill="#222">Top-30 Exited (13)</text>
  <rect x="260" y="185" width="260" height="28" fill="#d95f02" rx="4"/>
  <text x="532" y="204" font-size="13" font-weight="bold" fill="#222">13</text>

  <line x1="50" y1="242" x2="790" y2="242" stroke="#dddddd" stroke-width="1.5"/>
  <text x="50" y="272" font-size="14" font-weight="bold" fill="#111">Semiconductors &amp; Semiconductor Equipment (Top-30 Union: n = 4)</text>

  <text x="50" y="315" font-size="13" fill="#222">Mean Abs Rank Move</text>
  <rect x="260" y="295" width="230" height="28" fill="#7570b3" rx="4"/>
  <text x="502" y="314" font-size="13" font-weight="bold" fill="#222">11.5</text>

  <text x="50" y="360" font-size="13" fill="#222">Median Abs Rank Move</text>
  <rect x="260" y="340" width="8" height="28" fill="#666666" rx="4"/>
  <text x="278" y="359" font-size="13" font-weight="bold" fill="#222">0.0</text>

  <text x="50" y="405" font-size="12" fill="#555">Note: Full daily mktcap/price panel (panel_q1_q9.csv) is on server; local files provide summary tables.</text>
</svg>"""

with open("q1_market_cap/outputs/q1_full_overview_chart.svg", "w", encoding="utf-8") as f:
    f.write(svg)

md_path = "q1_market_cap/outputs/Q1_DEFINITION_AND_REPORT.md"
if os.path.exists(md_path):
    txt = open(md_path, encoding="utf-8").read()
    if "q1_full_overview_chart.svg" not in txt:
        txt += "\n- **Full Overview Chart:** `q1_full_overview_chart.svg` (17 retained, 13 newcomers, 13 exited; Semiconductors mean move 11.5, median move 0.0)\n"
        open(md_path, "w", encoding="utf-8").write(txt)

print("q1_full_overview_chart.svg yaratildi va hisobotga ulandi!")
