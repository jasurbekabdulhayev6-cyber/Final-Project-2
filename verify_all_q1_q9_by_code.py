import csv
import json
import math
import os
import re
import sys
import xml.etree.ElementTree as ET

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

DEFAULT_Q_DIRS = {
    1: "q1_ranking_newcomers",
    2: "q2_momentum_capital_flow",
    3: "q3_dispersion_and_valuation",
    4: "q4_data_quality_coverage",
    5: "q5_profitability_valuation",
    6: "q6_earnings_reaction",
    7: "q7_estimate_errors",
    8: "q8_debt_volatility",
    9: "q9_integrated_analysis",
}


def get_q_dir(q_num: int) -> str:
    prefix = f"q{q_num}_"
    for entry in sorted(os.listdir(_ROOT)):
        full = os.path.join(_ROOT, entry)
        if os.path.isdir(full) and entry.lower().startswith(prefix):
            return full
    return os.path.join(_ROOT, DEFAULT_Q_DIRS[q_num])


def parse_svg_num(raw: str | None) -> float | None:
    if raw is None:
        return 0.0
    s = str(raw).strip()
    if not s:
        return 0.0
    if s.endswith("%"):
        return None
    m = re.match(r"^[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?", s)
    if not m:
        return None
    val = float(m.group(0))
    return val if math.isfinite(val) else None


def is_bad_num(v: object) -> bool:
    if v is None or isinstance(v, bool):
        return False
    if isinstance(v, float):
        return not math.isfinite(v)
    s = str(v).strip().lower()
    return s in ("nan", "inf", "-inf", "infinity", "-infinity")


def check_svg_file(svg_path: str) -> list[str]:
    issues = []
    try:
        sz = os.path.getsize(svg_path)
        if sz < 500:
            issues.append(f"file too small ({sz} bytes)")
        tree = ET.parse(svg_path)
        root = tree.getroot()
        texts = []
        for elem in root.iter():
            tag = elem.tag.split("}")[-1]
            if tag == "text":
                x = parse_svg_num(elem.attrib.get("x", "0")) or 0.0
                y = parse_svg_num(elem.attrib.get("y", "0")) or 0.0
                lbl = "".join(elem.itertext()).strip()
                texts.append((x, y, lbl))
            elif tag == "rect":
                w = parse_svg_num(elem.attrib.get("width", "0"))
                h = parse_svg_num(elem.attrib.get("height", "0"))
                if w is None or h is None:
                    issues.append(
                        f"non-numeric rect dimension: width={elem.attrib.get('width')}, height={elem.attrib.get('height')}"
                    )
        for i in range(len(texts)):
            for j in range(i + 1, len(texts)):
                x1, y1, l1 = texts[i]
                x2, y2, l2 = texts[j]
                if abs(y1 - y2) < 4.0 and abs(x1 - x2) < max(60.0, 5.5 * min(len(l1), len(l2))):
                    issues.append(f"possible text overlap near ({x1:.0f},{y1:.0f}): '{l1}' vs '{l2}'")
    except ET.ParseError as exc:
        issues.append(f"XML parse error: {exc}")
    except OSError as exc:
        issues.append(f"OS error: {exc}")
    return issues


def main() -> None:
    audit_report = {
        "panel_check": {},
        "questions_check": {},
        "readme_check": {},
        "total_issues_found": 0,
    }
    total_issues = 0

    q9_out = os.path.join(get_q_dir(9), "outputs")
    os.makedirs(q9_out, exist_ok=True)
    panel_csv = os.path.join(q9_out, "q9_master_167_semiconductor_panel.csv")
    panel_issues = []
    panel_rows = []
    if not os.path.exists(panel_csv):
        panel_issues.append("missing q9_master_167_semiconductor_panel.csv")
    else:
        with open(panel_csv, encoding="utf-8-sig", errors="replace") as f:
            panel_rows = list(csv.DictReader(f))
        if len(panel_rows) != 167:
            panel_issues.append(f"expected 167 rows, got {len(panel_rows)}")
        for idx, r in enumerate(panel_rows):
            for k, v in r.items():
                if is_bad_num(v):
                    panel_issues.append(f"row {idx} col {k} has bad numeric value: {v}")
    total_issues += len(panel_issues)
    audit_report["panel_check"] = {
        "rows": len(panel_rows),
        "issues_count": len(panel_issues),
        "issues": panel_issues,
    }

    for q_num in range(1, 10):
        q_key = f"Q{q_num}"
        pfx = f"q{q_num}"
        out_sub = os.path.join(get_q_dir(q_num), "outputs")
        q_issues = []

        json_p = os.path.join(out_sub, f"{pfx}_econometric_results.json")
        csv_p = os.path.join(out_sub, f"{pfx}_ols_table.csv")
        md_p = os.path.join(out_sub, f"{pfx}_report.md")

        for fp in (json_p, csv_p, md_p):
            if not os.path.exists(fp):
                q_issues.append(f"missing {os.path.basename(fp)}")

        rels = []
        if os.path.exists(json_p):
            try:
                with open(json_p, encoding="utf-8") as f:
                    jobj = json.load(f)
                if jobj.get("sample_size_n") != 167:
                    q_issues.append(f"sample_size_n is {jobj.get('sample_size_n')} (expected 167)")
                rels = jobj.get("regression_and_correlation_results") or []
                for idx, rel in enumerate(rels):
                    if rel.get("n") != 167:
                        q_issues.append(f"pair[{idx}] n={rel.get('n')} (expected 167)")
                    for mk in ("pearson_r", "spearman_rho", "r2", "adj_r2", "beta1_slope", "beta0_intercept", "t_stat", "p_value", "rmse"):
                        if is_bad_num(rel.get(mk)):
                            q_issues.append(f"pair[{idx}] {mk} invalid: {rel.get(mk)}")
            except Exception as exc:
                q_issues.append(f"JSON error: {exc}")

        if os.path.exists(csv_p):
            with open(csv_p, encoding="utf-8-sig", errors="replace") as f:
                crows = list(csv.DictReader(f))
            if len(crows) != len(rels):
                q_issues.append(f"CSV row count ({len(crows)}) != JSON pairs count ({len(rels)})")
            for idx, cr in enumerate(crows):
                for k, v in cr.items():
                    if is_bad_num(v):
                        q_issues.append(f"CSV row {idx} {k} invalid: {v}")

        svgs = sorted(fn for fn in os.listdir(out_sub) if fn.endswith(".svg")) if os.path.isdir(out_sub) else []
        if len(svgs) < 2:
            q_issues.append(f"too few SVG charts ({len(svgs)})")
        for sfn in svgs:
            sp = os.path.join(out_sub, sfn)
            s_iss = check_svg_file(sp)
            if s_iss:
                q_issues.extend([f"{sfn}: {x}" for x in s_iss])

        total_issues += len(q_issues)
        audit_report["questions_check"][q_key] = {
            "pairs_count": len(rels),
            "svg_count": len(svgs),
            "svg_files": svgs,
            "issues_count": len(q_issues),
            "issues": q_issues,
        }

    readme_p = os.path.join(_ROOT, "README.md")
    rmd_issues = []
    if not os.path.exists(readme_p):
        rmd_issues.append("missing README.md")
    else:
        with open(readme_p, encoding="utf-8") as f:
            rtxt = f.read()
        for bad_tok in ("NaN", "Infinity", "-Infinity"):
            if re.search(rf"\b{re.escape(bad_tok)}\b", rtxt):
                rmd_issues.append(f"README contains {bad_tok}")
    total_issues += len(rmd_issues)
    audit_report["readme_check"] = {"issues_count": len(rmd_issues), "issues": rmd_issues}
    audit_report["total_issues_found"] = total_issues

    audit_path = os.path.join(q9_out, "q9_automated_code_verification.json")
    with open(audit_path, "w", encoding="utf-8") as f:
        json.dump(audit_report, f, indent=2, ensure_ascii=False)

    print(f"Panel rows: {len(panel_rows)} | Panel issues: {len(panel_issues)}")
    for q_num in range(1, 10):
        qk = f"Q{q_num}"
        info = audit_report["questions_check"][qk]
        print(f"  {qk}: pairs={info['pairs_count']}, svgs={info['svg_count']}, issues={info['issues_count']}")
        for iss in info["issues"][:5]:
            print("    !", iss)
    print(f"README issues: {len(rmd_issues)} | TOTAL ISSUES FOUND: {total_issues}")

    push_to_github("Run automated code verification across Q1-Q9 panel, tables, reports, and SVG charts")


if __name__ == "__main__":
    main()
