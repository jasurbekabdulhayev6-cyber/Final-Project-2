import csv
import json
import os
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def main():
    outdir = os.path.join("q3_cross_sector_correlation", "outputs")
    os.makedirs(outdir, exist_ok=True)

    md_path = os.path.join(outdir, "Q3_DEFINITION_AND_REPORT.md")
    json_path = os.path.join(outdir, "q3_complete_summary.json")
    csv_path = os.path.join(outdir, "q3_semiconductors_167.csv")
    svg_name = "q3_correlation_matrix.svg"
    all_in_one_path = os.path.join(outdir, "Q3_ALL_IN_ONE.md")

    md_txt = open(md_path, encoding="utf-8", errors="replace").read().strip() if os.path.exists(md_path) else ""
    json_txt = open(json_path, encoding="utf-8", errors="replace").read().strip() if os.path.exists(json_path) else "{}"

    full_167_lines = []
    if os.path.exists(csv_path):
        with open(csv_path, encoding="utf-8-sig", errors="replace") as f:
            for idx, r in enumerate(csv.DictReader(f), 1):
                code = (r.get("code_str") or "").strip()
                name = (r.get("name_en") or r.get("name") or "").strip()
                mkt = (r.get("market_en") or r.get("market") or "").strip()
                full_167_lines.append(f"{idx}. `{code}` | `{name}` | `{mkt}`")

    full_167_block = "\n".join(full_167_lines) if full_167_lines else "_Ro'yxat topilmadi._"

    combined = (
        "# Q3: Bitta Yakuniy Fayl (Hisobot, Grafik, 167 Kompaniya Ro'yxati va JSON)\n\n"
        "## Grafik (Rasm)\n"
        f"![Q3 Correlation Matrix]({svg_name})\n\n"
        "---\n\n"
        "## Asosiy Hisobot\n\n"
        + md_txt
        + "\n\n---\n\n"
        + f"## Barcha {len(full_167_lines)} ta Semiconductors Kompaniyasi (`sector_en`)\n\n"
        + full_167_block
        + "\n\n---\n\n"
        + "## To'liq JSON Xulosa\n\n```json\n"
        + json_txt
        + "\n```\n"
    )

    with open(all_in_one_path, "w", encoding="utf-8") as f:
        f.write(combined)

    print("Yagona Q3 fayl (rasm va 167 kompaniya bilan) tayyor:", all_in_one_path)
    push_to_github("Update Q3_ALL_IN_ONE.md with SVG chart, all 167 Semiconductors companies, and full summary")


if __name__ == "__main__":
    main()
