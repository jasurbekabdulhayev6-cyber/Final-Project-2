import os

os.makedirs("q1_market_cap/outputs", exist_ok=True)
svg = """<svg xmlns="http://www.w3.org/2000/svg" width="760" height="320">
  <rect width="100%" height="100%" fill="#ffffff"/>
  <text x="60" y="36" font-size="16" font-weight="bold" fill="#111">Q1: Semiconductors Top-30 Rank Movement (2024-03-27 to 2026-09-02)</text>
  <text x="60" y="95" font-size="13" fill="#222">Mean Abs Move (11.5)</text>
  <rect x="220" y="75" width="345" height="30" fill="#d95f02" rx="4"/>
  <text x="575" y="95" font-size="13" fill="#222">11.5</text>
  <text x="60" y="150" font-size="13" fill="#222">Median Abs Move (0.0)</text>
  <rect x="220" y="130" width="6" height="30" fill="#4c78a8" rx="4"/>
  <text x="236" y="150" font-size="13" fill="#222">0.0</text>
  <text x="60" y="215" font-size="12" fill="#555">Market Top-30: 17 retained | 13 newcomers | 13 exited (n_top30_union in sector = 4)</text>
</svg>"""

with open("q1_market_cap/outputs/q1_semiconductors_rank_move.svg", "w", encoding="utf-8") as f:
    f.write(svg)

md_path = "q1_market_cap/outputs/Q1_DEFINITION_AND_REPORT.md"
if os.path.exists(md_path):
    txt = open(md_path, encoding="utf-8").read()
    if "q1_semiconductors_rank_move.svg" not in txt:
        open(md_path, "w", encoding="utf-8").write(txt + "\n- **Chart:** `q1_semiconductors_rank_move.svg`\n")

print("Q1 SVG grafik va hisobot havolasi tayyor!")
