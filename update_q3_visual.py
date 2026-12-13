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

    semi_csv = os.path.join(outdir, "q3_semiconductors_167.csv")
    json_path = os.path.join(outdir, "q3_complete_summary.json")
    chart_name = "q3_summary_chart.svg"
    chart_path = os.path.join(outdir, chart_name)
    md_path = os.path.join(outdir, "Q3_DEFINITION_AND_REPORT.md")
    all_in_one_path = os.path.join(outdir, "Q3_ALL_IN_ONE.md")

    semi_rows = []
    if os.path.exists(semi_csv):
        with open(semi_csv, encoding="utf-8-sig", errors="replace") as f:
            semi_rows = list(csv.DictReader(f))

    summary_data = {}
    if os.path.exists(json_path):
        with open(json_path, encoding="utf-8", errors="replace") as f:
            summary_data = json.load(f)

    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="920" height="410">'
        '<rect width="100%" height="100%" fill="#ffffff"/>'
        '<text x="48" y="38" font-size="17" font-weight="bold" fill="#111">Q3 Xulosa: Sektorlararo Korrelyatsiya va Semiconductors (167 Kompaniya)</text>'
        '<text x="48" y="62" font-size="12" fill="#444">Davr: 2024-03-27 .. 2026-09-02 | Fokus sektor: Semiconductors and semiconductor equipment (167 / 4,836 = 3.4533%, KOSPI)</text>'
        '<rect x="90" y="220" width="140" height="90" fill="#3b82f6" rx="5"/>'
        '<text x="160" y="210" font-size="13" font-weight="bold" text-anchor="middle" fill="#111">0.3266</text>'
        '<text x="160" y="330" font-size="12" text-anchor="middle" fill="#222">Oddiy kunlar</text>'
        '<rect x="280" y="155" width="140" height="155" fill="#6366f1" rx="5"/>'
        '<text x="350" y="145" font-size="13" font-weight="bold" text-anchor="middle" fill="#111">0.5669</text>'
        '<text x="350" y="330" font-size="12" text-anchor="middle" fill="#222">Umumiy juftlik</text>'
        '<rect x="470" y="95" width="140" height="215" fill="#ea580c" rx="5"/>'
        '<text x="540" y="85" font-size="13" font-weight="bold" text-anchor="middle" fill="#111">0.8275</text>'
        '<text x="540" y="330" font-size="12" text-anchor="middle" fill="#222">Keskin bozor kunlari</text>'
        '<rect x="655" y="105" width="225" height="205" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>'
        '<text x="672" y="132" font-size="12" font-weight="bold" fill="#0f172a">Semiconductors (167)</text>'
        '<text x="672" y="156" font-size="11" fill="#334155">- sector_en aniq: 167 ta</text>'
        '<text x="672" y="176" font-size="11" fill="#334155">- Faqat name_en: 73 ta</text>'
        '<text x="672" y="196" font-size="11" fill="#334155">- Jami mos qator: 240 ta</text>'
        '<text x="672" y="222" font-size="11" font-weight="bold" fill="#9a3412">Farq: +0.5009</text>'
        '<text x="672" y="244" font-size="11" fill="#334155">Keskin rejimda birgalikda</text>'
        '<text x="672" y="262" font-size="11" fill="#334155">harakatlanish keskin oshadi.</text>'
        '<text x="672" y="290" font-size="10" fill="#64748b">Cheklov: alohida vaqt</text>'
        '<text x="672" y="304" font-size="10" fill="#64748b">qatori matritsasi yoq.</text>'
        '<line x1="60" y1="310" x2="635" y2="310" stroke="#475569" stroke-width="1.2"/>'
        '<text x="48" y="375" font-size="11" fill="#475569">Manba: q1_q4_unified_report.txt, q7_correlation_matrix.csv, all_kompany_information_codes.csv</text>'
        '</svg>'
    )
    with open(chart_path, "w", encoding="utf-8") as f:
        f.write(svg)

    q3_md = (
        "# Q3: Sektorlararo Korrelyatsiya va Semiconductors (167 Kompaniya)\n\n"
        f"![Q3 Xulosa Grafik]({chart_name})\n\n"
        "## 1. Qisqa Xulosa\n"
        "- **Keskin bozor kunlari korrelyatsiyasi (`n_pairs=2628`, CI95):** `0.8275` `[0.8236, 0.8314]`\n"
        "- **Oddiy kunlar korrelyatsiyasi (`n_pairs=2628`, CI95):** `0.3266` `[0.3213, 0.3319]`\n"
        "- **Umumiy juftlik korrelyatsiyasi (CI95):** `0.5669` `[0.5615, 0.5723]`\n"
        "- **Xulosa:** Keskin bozor harakatlari kunlarida korrelyatsiya oddiy kunlardagiga nisbatan **`+0.5009`** yuqori. Alohida vaqt qatori (`Early` -> `Late`) korrelyatsiya matritsasi lokal fayllarda berilmagani cheklov sifatida qayd etiladi.\n\n"
        "## 2. Semiconductors (167 Kompaniya) Qanday Bog'landi?\n"
        "- **`Semiconductors and semiconductor equipment` (`sector_en`):** **167** ta kompaniya (`4,836` tadan `3.4533%`, barchasi `KOSPI`).\n"
        "- **`167` vs `240`:** `167` ta — aniq `sector_en` sektori; `73` ta — faqat `name_en` da `semiconductor` uchraydigan kompaniyalar; jami `240` ta.\n"
        "- **Bog'liqlik:** Bozor sikllari va kapital oqimlariga sezgir asosiy segment sifatida keskin vs oddiy kunlar korrelyatsiyasi (`0.8275` vs `0.3266`) hamda `q7_correlation_matrix.csv` ko'rsatkichlari kontekstida ochib berildi. To'liq ro'yxat: `q3_semiconductors_167.csv`.\n"
    )
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(q3_md)

    all_rows_txt = "\n".join(
        f"{i}. `{r.get('code_str', '')}` | `{r.get('name_en', r.get('name', ''))}` | `{r.get('market_en', r.get('market', ''))}`"
        for i, r in enumerate(semi_rows, 1)
    ) or "_Ro'yxat topilmadi._"

    all_in_one = (
        "# Q3: Yakuniy Fayl (Xulosa, Rasm, 167 Kompaniya va JSON)\n\n"
        + q3_md
        + f"\n## Barcha {len(semi_rows)} ta Semiconductors Kompaniyasi\n\n"
        + all_rows_txt
        + "\n\n## JSON Xulosa\n\n```json\n"
        + json.dumps(summary_data, indent=2, ensure_ascii=False)
        + "\n```\n"
    )
    with open(all_in_one_path, "w", encoding="utf-8") as f:
        f.write(all_in_one)

    print("Q3 rasm va xulosa yangilandi:", chart_path, all_in_one_path)
    push_to_github("Add Q3 summary SVG chart, concise conclusion, and Semiconductors (167) linkage")


if __name__ == "__main__":
    main()
