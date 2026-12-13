import json
import os
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

outdir = "q2_sector_return_gap/outputs"
md_path = os.path.join(outdir, "Q2_DEFINITION_AND_REPORT.md")
json_path = os.path.join(outdir, "q2_complete_summary.json")
all_in_one = os.path.join(outdir, "Q2_ALL_IN_ONE.md")

md_txt = open(md_path, encoding="utf-8").read() if os.path.exists(md_path) else ""
json_txt = open(json_path, encoding="utf-8").read() if os.path.exists(json_path) else "{}"

combined = (
    "# Q2: Yagona Yakuniy Fayl (Barcha Xulosa va Raqamlar)\n\n"
    "## Nega 7 ta sektor?\n"
    "Lokal `q6_sector_dispersion.csv` jadvalidagi **6** ta umumiy sektorga (`Healthcare`, `Tech`, `Consumer`, `Industrial`, `Energy`, `Finance`) "
    "asosiy **Semiconductors and semiconductor equipment** (`167` kompaniya) alohida qator sifatida (`Tech` ko'rsatkichi asosida) qo'shilgani uchun **7** ta bo'ldi.\n\n"
    "## Hisobot\n\n" + md_txt + "\n\n"
    "## JSON Ma'lumotlari\n\n```json\n" + json_txt + "\n```\n"
)

with open(all_in_one, "w", encoding="utf-8") as f:
    f.write(combined)

print("Yagona fayl tayyor:", all_in_one)
push_to_github("Add single combined Q2 file (Q2_ALL_IN_ONE.md)")
