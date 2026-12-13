from collections import Counter
import csv
import json
import math
import os
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

FOCUS_SECTOR = "Semiconductors and semiconductor equipment"
DEBT_KEYS = ("debt", "leverage", "lev", "부채", "레버리지", "차입")
ERR_KEYS = ("est_error", "estimate_error", "surprise", "err", "error", "reaction", "car", "bhar", "abret", "오차", "서프라이즈", "반응")
VOL_KEYS = ("volatility", "vol", "std", "stdev", "sigma", "return", "ret", "변동성", "수익률")


def load_167_semiconductors() -> tuple[list[dict], int, dict[str, str]]:
    ext_root = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub"
    comp_path = os.path.join(ext_root, "all_kompany_information_codes", "all_kompany_information_codes.csv")

    companies = []
    total_catalog = 0
    key_to_code = {}

    with open(comp_path, encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            total_catalog += 1
            sec_en = (row.get("sector_en") or "").strip()
            if FOCUS_SECTOR.lower() in sec_en.lower():
                item = dict(row)
                companies.append(item)
                canon = (item.get("code_str") or item.get("code") or item.get("ticker") or item.get("name_en") or "").strip()
                if not canon:
                    continue
                for k in ("code_str", "code", "ticker", "stock_code"):
                    val = (item.get(k) or "").strip()
                    if val:
                        key_to_code[val.lower()] = canon
                        key_to_code[val.lstrip("0").lower()] = canon
                for k in ("name_en", "name", "company_name"):
                    val = (item.get(k) or "").strip()
                    if val and len(val) >= 3:
                        key_to_code[val.lower()] = canon

    return companies, total_catalog, key_to_code


def to_float(val: object) -> float | None:
    if val is None:
        return None
    s = str(val).strip().replace(",", "").replace("%", "")
    if not s or s.lower() in ("nan", "null", "none", "inf", "-inf", "na", "n/a"):
        return None
    try:
        x = float(s)
        if math.isfinite(x):
            return x
    except ValueError:
        return None
    return None


def match_col(fieldnames: list[str], patterns: tuple[str, ...]) -> str | None:
    low_map = {fn: fn.lower().strip() for fn in fieldnames if fn}
    for fn, low in low_map.items():
        if any(p in low for p in patterns):
            return fn
    return None


def pearson_and_ols(xs: list[float], ys: list[float]) -> dict:
    n = len(xs)
    if n < 3:
        return {"n": n, "pearson_r": None, "r2": None, "slope": None, "intercept": None}
    mx = sum(xs) / n
    my = sum(ys) / n
    s_xx = sum((x - mx) ** 2 for x in xs)
    s_yy = sum((y - my) ** 2 for y in ys)
    s_xy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if s_xx <= 1e-15 or s_yy <= 1e-15:
        return {"n": n, "pearson_r": None, "r2": None, "slope": None, "intercept": None}
    r = s_xy / math.sqrt(s_xx * s_yy)
    slope = s_xy / s_xx
    intercept = my - slope * mx
    return {
        "n": n,
        "pearson_r": round(r, 6),
        "r2": round(r * r, 6),
        "slope": round(slope, 6),
        "intercept": round(intercept, 6),
    }


def extract_numeric_metrics_from_files(scan_json_path: str, key_to_code: dict[str, str], exclude_dir: str) -> tuple[list[dict], list[dict]]:
    candidate_files = set()
    if os.path.exists(scan_json_path):
        with open(scan_json_path, encoding="utf-8") as f:
            sdata = json.load(f)
        repo_scan = sdata.get("repository_scan") or {}
        for item in (repo_scan.get("matched_files_167_with_q9_terms") or []):
            rel = item.get("file")
            if rel:
                candidate_files.add(os.path.normpath(os.path.join(r"C:\Users\ABDURASUL_PC", rel)))
        for item in (repo_scan.get("related_q9_files") or []):
            rel = item.get("file")
            if rel:
                candidate_files.add(os.path.normpath(os.path.join(r"C:\Users\ABDURASUL_PC", rel)))

    norm_excl = os.path.normcase(os.path.abspath(exclude_dir))
    observations = []
    source_stats = []

    for p in sorted(candidate_files):
        if not os.path.isfile(p):
            continue
        if os.path.normcase(os.path.abspath(p)).startswith(norm_excl):
            continue
        low = p.lower()
        if os.path.getsize(p) > 35_000_000:
            continue

        added_here = 0
        cols_found = []

        if low.endswith(".csv"):
            try:
                with open(p, encoding="utf-8-sig", errors="replace") as f:
                    reader = csv.DictReader(f)
                    fns = reader.fieldnames or []
                    c_debt = match_col(fns, DEBT_KEYS)
                    c_err = match_col(fns, ERR_KEYS)
                    c_vol = match_col(fns, VOL_KEYS)
                    c_code = match_col(fns, ("code", "ticker", "종목", "name", "company"))
                    cols_found = [x for x in (c_debt, c_err, c_vol) if x]
                    if cols_found:
                        for row in reader:
                            firm = None
                            if c_code:
                                raw_f = (row.get(c_code) or "").strip().lower()
                                firm = key_to_code.get(raw_f) or key_to_code.get(raw_f.lstrip("0"))
                            if not firm:
                                joined = " ".join(str(v or "") for v in row.values()).lower()
                                for k, c_val in key_to_code.items():
                                    if k in joined:
                                        firm = c_val
                                        break
                            if not firm:
                                continue
                            d_val = to_float(row.get(c_debt)) if c_debt else None
                            e_val = to_float(row.get(c_err)) if c_err else None
                            v_val = to_float(row.get(c_vol)) if c_vol else None
                            if any(x is not None for x in (d_val, e_val, v_val)):
                                observations.append({
                                    "firm": firm,
                                    "source_file": os.path.relpath(p, r"C:\Users\ABDURASUL_PC"),
                                    "debt": d_val,
                                    "est_or_reaction": e_val,
                                    "vol_or_ret": v_val,
                                })
                                added_here += 1
            except OSError:
                continue

        elif low.endswith(".json"):
            try:
                with open(p, encoding="utf-8", errors="replace") as f:
                    data = json.load(f)
                records = data if isinstance(data, list) else (data.get("records") or data.get("data") or data.get("rows") or [])
                if isinstance(records, list):
                    for rec in records:
                        if not isinstance(rec, dict):
                            continue
                        firm = None
                        for fk in ("code_str", "code", "ticker", "firm", "name_en", "name"):
                            fv = str(rec.get(fk) or "").strip().lower()
                            if fv in key_to_code:
                                firm = key_to_code[fv]
                                break
                        if not firm:
                            continue
                        d_val = None
                        e_val = None
                        v_val = None
                        for rk, rv in rec.items():
                            rkl = str(rk).lower()
                            num = to_float(rv)
                            if num is None:
                                continue
                            if d_val is None and any(k in rkl for k in DEBT_KEYS):
                                d_val = num
                            elif e_val is None and any(k in rkl for k in ERR_KEYS):
                                e_val = num
                            elif v_val is None and any(k in rkl for k in VOL_KEYS):
                                v_val = num
                        if any(x is not None for x in (d_val, e_val, v_val)):
                            observations.append({
                                "firm": firm,
                                "source_file": os.path.relpath(p, r"C:\Users\ABDURASUL_PC"),
                                "debt": d_val,
                                "est_or_reaction": e_val,
                                "vol_or_ret": v_val,
                            })
                            added_here += 1
            except (OSError, ValueError):
                continue

        if added_here > 0:
            source_stats.append({
                "file": os.path.relpath(p, r"C:\Users\ABDURASUL_PC"),
                "numeric_rows_extracted": added_here,
                "matched_columns": cols_found,
            })

    return observations, source_stats


def main() -> None:
    q9_dir = os.path.join(_ROOT, "q9_integrated_analysis")
    outdir = os.path.join(q9_dir, "outputs")
    os.makedirs(outdir, exist_ok=True)

    companies, total_catalog, key_to_code = load_167_semiconductors()
    semi_csv_path = os.path.join(outdir, "q9_semiconductors_167.csv")
    if companies:
        with open(semi_csv_path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(companies[0].keys()))
            w.writeheader()
            w.writerows(companies)

    scan_json_path = os.path.join(outdir, "q9_history_and_repo_scan.json")
    scan_data = {}
    if os.path.exists(scan_json_path):
        with open(scan_json_path, encoding="utf-8") as f:
            scan_data = json.load(f)

    observations, source_stats = extract_numeric_metrics_from_files(scan_json_path, key_to_code, outdir)

    by_firm = {}
    for obs in observations:
        by_firm.setdefault(obs["firm"], {"debt": [], "err_react": [], "vol_or_ret": []})
        if obs["debt"] is not None:
            by_firm[obs["firm"]]["debt"].append(obs["debt"])
        if obs["est_or_reaction"] is not None:
            by_firm[obs["firm"]]["err_react"].append(obs["est_or_reaction"])
        if obs["vol_or_ret"] is not None:
            by_firm[obs["firm"]]["vol_or_ret"].append(obs["vol_or_ret"])

    firm_table = []
    for firm, vals in sorted(by_firm.items()):
        d_mean = round(sum(vals["debt"]) / len(vals["debt"]), 6) if vals["debt"] else None
        e_mean = round(sum(vals["err_react"]) / len(vals["err_react"]), 6) if vals["err_react"] else None
        v_mean = round(sum(vals["vol_or_ret"]) / len(vals["vol_or_ret"]), 6) if vals["vol_or_ret"] else None
        firm_table.append({
            "firm": firm,
            "debt_mean": d_mean,
            "est_or_reaction_mean": e_mean,
            "vol_or_ret_mean": v_mean,
            "n_debt": len(vals["debt"]),
            "n_err_react": len(vals["err_react"]),
            "n_vol_ret": len(vals["vol_or_ret"]),
        })

    numeric_csv_path = os.path.join(outdir, "q9_numeric_firm_table.csv")
    with open(numeric_csv_path, "w", newline="", encoding="utf-8-sig") as f:
        fields = ["firm", "debt_mean", "est_or_reaction_mean", "vol_or_ret_mean", "n_debt", "n_err_react", "n_vol_ret"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(firm_table)

    pairs_dv = [(r["debt_mean"], r["vol_or_ret_mean"]) for r in firm_table if r["debt_mean"] is not None and r["vol_or_ret_mean"] is not None]
    pairs_ev = [(r["est_or_reaction_mean"], r["vol_or_ret_mean"]) for r in firm_table if r["est_or_reaction_mean"] is not None and r["vol_or_ret_mean"] is not None]
    pairs_de = [(r["debt_mean"], r["est_or_reaction_mean"]) for r in firm_table if r["debt_mean"] is not None and r["est_or_reaction_mean"] is not None]

    rel_debt_vol = pearson_and_ols([a for a, _ in pairs_dv], [b for _, b in pairs_dv])
    rel_err_vol = pearson_and_ols([a for a, _ in pairs_ev], [b for _, b in pairs_ev])
    rel_debt_err = pearson_and_ols([a for a, _ in pairs_de], [b for _, b in pairs_de])

    tertile_table = []
    if pairs_dv:
        sorted_dv = sorted(pairs_dv, key=lambda x: x[0])
        k = len(sorted_dv)
        cuts = [(0, k // 3, "Low Debt"), (k // 3, (2 * k) // 3, "Mid Debt"), ((2 * k) // 3, k, "High Debt")]
        for i0, i1, t_name in cuts:
            chunk = sorted_dv[i0:i1]
            if chunk:
                tertile_table.append({
                    "tier": t_name,
                    "n_firms": len(chunk),
                    "avg_debt": round(sum(x for x, _ in chunk) / len(chunk), 6),
                    "avg_vol_or_ret": round(sum(y for _, y in chunk) / len(chunk), 6),
                })

    market_counts = Counter(
        (r.get("market_en") or r.get("market") or "Unknown").strip() or "Unknown"
        for r in companies
    )
    share_pct = round((len(companies) / total_catalog) * 100, 4) if total_catalog else 0.0

    question_en = (
        "Among the 167 companies in the Semiconductors and semiconductor equipment sector (KOSPI), "
        "how do financial leverage/debt ratios, earnings estimate errors or announcement reactions, "
        "and return volatility relate to one another?"
    )

    formulas_used = {
        "firm_mean": "mean_i = (1 / n_i) * sum_{t=1}^{n_i} x_{i,t}",
        "pearson_r": "r = sum((x_i - mean_x)*(y_i - mean_y)) / sqrt(sum((x_i - mean_x)^2) * sum((y_i - mean_y)^2))",
        "ols_linear_fit": "y_hat = b0 + b1 * x, where b1 = sum((x_i - mean_x)*(y_i - mean_y)) / sum((x_i - mean_x)^2) and b0 = mean_y - b1 * mean_x",
        "r_squared": "R^2 = r^2",
    }

    chart_name = "q9_summary_chart.svg"
    chart_path = os.path.join(outdir, chart_name)

    def sy(val: float, max_val: float) -> int:
        capped = min(max(val, 0.0), max_val)
        return int(round(345 - (capped / max_val) * 210))

    repo_scan = scan_data.get("repository_scan") or {}
    f167_files = len(repo_scan.get("matched_files_167_with_q9_terms") or [])
    f167_lines = int(repo_scan.get("total_167_q9_lines") or 0)

    bar_specs = [
        ("167 Firms", float(len(companies)), str(len(companies)), "#2563eb", "#dbeafe", 115),
        ("167+Q9 Files", float(f167_files), str(f167_files), "#d97706", "#fef3c7", 225),
        ("Num Firms", float(len(firm_table)), str(len(firm_table)), "#059669", "#d1fae5", 335),
        ("DV Pairs", float(len(pairs_dv)), str(len(pairs_dv)), "#7c3aed", "#ede9fe", 445),
    ]

    left_grid = []
    for g in [0, 50, 100, 150, 200]:
        yp = sy(g, 200.0)
        left_grid.append(
            f'<line x1="98" y1="{yp}" x2="545" y2="{yp}" stroke="#e2e8f0" stroke-width="0.8"/>'
            f'<text x="90" y="{yp+4}" font-size="10.5" text-anchor="end" fill="#334155">{g}</text>'
        )

    left_bars = []
    for lbl, sval, rlbl, fc, bc, bx in bar_specs:
        ty = sy(sval, 200.0)
        bh = max(2, 345 - ty)
        left_bars.append(
            f'<rect x="{bx}" y="135" width="64" height="210" fill="{bc}" opacity="0.35" rx="3"/>'
            f'<rect x="{bx}" y="{ty}" width="64" height="{bh}" fill="{fc}" rx="3"/>'
            f'<text x="{bx+32}" y="{ty-6}" font-size="10.5" font-weight="bold" text-anchor="middle" fill="{fc}">{rlbl}</text>'
            f'<text x="{bx+32}" y="367" font-size="10" font-weight="bold" text-anchor="middle" fill="#0f172a">{lbl}</text>'
        )

    r_dv = rel_debt_vol["pearson_r"] if rel_debt_vol["pearson_r"] is not None else 0.0
    r_ev = rel_err_vol["pearson_r"] if rel_err_vol["pearson_r"] is not None else 0.0
    r_de = rel_debt_err["pearson_r"] if rel_debt_err["pearson_r"] is not None else 0.0

    def ry(r_val: float) -> int:
        clamped = min(max(r_val, -1.0), 1.0)
        return int(round(240 - clamped * 105))

    corr_bars = [
        ("Debt-Vol r", r_dv, f"{r_dv:+.4f}" if rel_debt_vol["pearson_r"] is not None else "N/A", "#2563eb", 715),
        ("Err/Rx-Vol r", r_ev, f"{r_ev:+.4f}" if rel_err_vol["pearson_r"] is not None else "N/A", "#dc2626", 845),
        ("Debt-Err/Rx r", r_de, f"{r_de:+.4f}" if rel_debt_err["pearson_r"] is not None else "N/A", "#059669", 975),
    ]

    right_elems = [
        f'<line x1="655" y1="{ry(1.0)}" x2="1085" y2="{ry(1.0)}" stroke="#e2e8f0" stroke-width="0.8"/>',
        f'<text x="647" y="{ry(1.0)+4}" font-size="10" text-anchor="end" fill="#334155">+1.0</text>',
        f'<line x1="655" y1="{ry(0.0)}" x2="1085" y2="{ry(0.0)}" stroke="#64748b" stroke-width="1.2"/>',
        f'<text x="647" y="{ry(0.0)+4}" font-size="10" text-anchor="end" fill="#334155">0.0</text>',
        f'<line x1="655" y1="{ry(-1.0)}" x2="1085" y2="{ry(-1.0)}" stroke="#e2e8f0" stroke-width="0.8"/>',
        f'<text x="647" y="{ry(-1.0)+4}" font-size="10" text-anchor="end" fill="#334155">-1.0</text>',
    ]
    zero_y = ry(0.0)
    for lbl, rval, rstr, fc, bx in corr_bars:
        yy = ry(rval)
        top_b = min(zero_y, yy)
        h_b = max(2, abs(yy - zero_y))
        lbl_y = top_b - 6 if yy <= zero_y else top_b + h_b + 14
        right_elems.append(
            f'<rect x="{bx}" y="{top_b}" width="72" height="{h_b}" fill="{fc}" rx="3"/>'
            f'<text x="{bx+36}" y="{lbl_y}" font-size="10.5" font-weight="bold" text-anchor="middle" fill="{fc}">{rstr}</text>'
            f'<text x="{bx+36}" y="367" font-size="10" font-weight="bold" text-anchor="middle" fill="#0f172a">{lbl}</text>'
        )

    svg_lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="480" viewBox="0 0 1140 480">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<text x="42" y="33" font-size="17" font-weight="bold" fill="#0f172a">Q9 (167 Semiconductors): Extracted Numeric Counts &amp; Correlations</text>',
        f'<text x="42" y="54" font-size="11.5" fill="#475569">Exclusive Scope: Semiconductors and semiconductor equipment ({len(companies)} / {total_catalog} = {share_pct}%) | KOSPI 100% | Matched lines: {f167_lines}</text>',
        f'<text x="42" y="73" font-size="11" fill="#1d4ed8">Numeric rows extracted: {len(observations)} across {len(source_stats)} source files | Firms with numeric values: {len(firm_table)}</text>',
        '<line x1="42" y1="85" x2="1100" y2="85" stroke="#cbd5e1" stroke-width="1.2"/>',

        '<text x="105" y="110" font-size="12.5" font-weight="bold" fill="#0f172a">A. Sample &amp; Numeric Extraction Counts (167 Firms)</text>',
        *left_grid,
        *left_bars,
        '<line x1="105" y1="130" x2="105" y2="345" stroke="#334155" stroke-width="1.4"/>',
        '<line x1="105" y1="345" x2="545" y2="345" stroke="#334155" stroke-width="1.4"/>',
        '<text x="325" y="392" font-size="11" font-weight="bold" text-anchor="middle" fill="#334155">Counts Within 167-Company Semiconductor Scope</text>',

        '<text x="655" y="110" font-size="12.5" font-weight="bold" fill="#0f172a">B. Empirical Pearson Correlations (r in [-1, +1])</text>',
        *right_elems,
        '<line x1="655" y1="130" x2="655" y2="345" stroke="#334155" stroke-width="1.4"/>',
        '<line x1="655" y1="345" x2="1085" y2="345" stroke="#334155" stroke-width="1.4"/>',
        '<text x="870" y="392" font-size="11" font-weight="bold" text-anchor="middle" fill="#334155">Pairwise Correlations From Extracted Numeric Columns</text>',

        '<line x1="42" y1="415" x2="1100" y2="415" stroke="#e2e8f0" stroke-width="1.2"/>',
        '<text x="42" y="438" font-size="10.5" fill="#64748b">Sources: q9_numeric_firm_table.csv, q9_history_and_repo_scan.json, q9_semiconductors_167.csv</text>',
        '</svg>',
    ]
    with open(chart_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg_lines))

    summary = {
        "status": "recalculated_from_extracted_numeric_columns_167_semiconductors",
        "question_en": question_en,
        "period": "2024-03-27 to 2026-09-02",
        "focus_sector": FOCUS_SECTOR,
        "exclusive_167_scope": True,
        "companies_count": len(companies),
        "total_catalog_companies": total_catalog,
        "sector_share_pct": share_pct,
        "market_breakdown": dict(market_counts),
        "formulas_used": formulas_used,
        "numeric_extraction": {
            "total_numeric_observations": len(observations),
            "source_files_with_numeric_rows": len(source_stats),
            "firms_with_numeric_metrics": len(firm_table),
            "source_files_detail": source_stats[:25],
        },
        "empirical_relationships": {
            "debt_vs_volatility_or_return": rel_debt_vol,
            "est_error_or_reaction_vs_volatility_or_return": rel_err_vol,
            "debt_vs_est_error_or_reaction": rel_debt_err,
            "debt_tertile_table": tertile_table,
        },
        "firm_numeric_table_sample": firm_table[:50],
    }
    json_path = os.path.join(outdir, "q9_complete_summary.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    rel_rows_md = "\n".join([
        f"| Debt vs. Vol/Ret | `{rel_debt_vol['n']}` | `{rel_debt_vol['pearson_r']}` | `{rel_debt_vol['r2']}` | `{rel_debt_vol['slope']}` | `{rel_debt_vol['intercept']}` |",
        f"| EstErr/Reaction vs. Vol/Ret | `{rel_err_vol['n']}` | `{rel_err_vol['pearson_r']}` | `{rel_err_vol['r2']}` | `{rel_err_vol['slope']}` | `{rel_err_vol['intercept']}` |",
        f"| Debt vs. EstErr/Reaction | `{rel_debt_err['n']}` | `{rel_debt_err['pearson_r']}` | `{rel_debt_err['r2']}` | `{rel_debt_err['slope']}` | `{rel_debt_err['intercept']}` |",
    ])

    tertile_md = "\n".join(
        f"| {t['tier']} | `{t['n_firms']}` | `{t['avg_debt']}` | `{t['avg_vol_or_ret']}` |"
        for t in tertile_table
    ) or "| No paired debt & vol/ret numeric rows found | - | - | - |"

    firm_sample_md = "\n".join(
        f"| `{r['firm']}` | `{r['debt_mean']}` | `{r['est_or_reaction_mean']}` | `{r['vol_or_ret_mean']}` | `{r['n_debt']}/{r['n_err_react']}/{r['n_vol_ret']}` |"
        for r in firm_table[:30]
    ) or "| No numeric rows extracted from matched files | - | - | - | 0/0/0 |"

    md_en = (
        "# Q9: Recalculated Numeric Analysis (167 Semiconductor Companies)\n\n"
        f"![Q9 Summary Chart]({chart_name})\n\n"
        "## 1. Research Question\n"
        f"> **{question_en}**\n\n"
        "## 2. Formulas Used\n"
        f"- **Firm Mean:** `{formulas_used['firm_mean']}`\n"
        f"- **Pearson Correlation:** `{formulas_used['pearson_r']}`\n"
        f"- **OLS Linear Regression:** `{formulas_used['ols_linear_fit']}`\n"
        f"- **Coefficient of Determination:** `{formulas_used['r_squared']}`\n\n"
        "## 3. Numeric Extraction Summary (167 Semiconductor Firms)\n"
        f"- **Extracted Numeric Observations:** **`{len(observations)}`** across **`{len(source_stats)}`** source files and **`{len(firm_table)}`** semiconductor companies (full table saved to `q9_numeric_firm_table.csv`).\n\n"
        "## 4. Pairwise Empirical Relationships\n\n"
        "| Pair | N Firms | Pearson r | R^2 | Slope (b1) | Intercept (b0) |\n"
        "| --- | --- | --- | --- | --- | --- |\n"
        f"{rel_rows_md}\n\n"
        "## 5. Debt Tier Table (Debt vs. Volatility/Return)\n\n"
        "| Debt Tier | N Firms | Avg Debt | Avg Vol/Return |\n"
        "| --- | --- | --- | --- |\n"
        f"{tertile_md}\n\n"
        "## 6. Numeric Firm Table Sample (First 30 Firms)\n\n"
        "| Firm | Debt Mean | EstErr/Reaction Mean | Vol/Return Mean | Counts (D/E/V) |\n"
        "| --- | --- | --- | --- | --- |\n"
        f"{firm_sample_md}\n"
    )
    md_path = os.path.join(outdir, "Q9_DEFINITION_AND_REPORT.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_en)

    all_in_one_path = os.path.join(outdir, "Q9_ALL_IN_ONE.md")
    with open(all_in_one_path, "w", encoding="utf-8") as f:
        f.write(
            "# Q9: Recalculated Master Report (167 Semiconductor Companies)\n\n"
            + md_en
            + "\n\n## Complete JSON Summary\n\n```json\n"
            + json.dumps(summary, indent=2, ensure_ascii=False)
            + "\n```\n"
        )

    print(f"Extracted numeric rows: {len(observations)} across {len(source_stats)} files ({len(firm_table)} firms)")
    print(f"Debt vs Vol/Ret: {rel_debt_vol}")
    print(f"EstErr/Reaction vs Vol/Ret: {rel_err_vol}")
    print(f"Debt vs EstErr/Reaction: {rel_debt_err}")
    push_to_github("Recalculate Q9 from extracted numeric columns for 167 semiconductor firms")


if __name__ == "__main__":
    main()
