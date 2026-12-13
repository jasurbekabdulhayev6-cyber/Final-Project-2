import csv
import json
import math
import os
import sys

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


def to_float(val: object) -> float | None:
    if val is None or isinstance(val, bool):
        return None
    s = str(val).strip().replace(",", "").replace("%", "")
    if not s or s.lower() in ("nan", "null", "none", "inf", "-inf", "na", "n/a"):
        return None
    try:
        x = float(s)
        return x if math.isfinite(x) else None
    except ValueError:
        return None


def quantile(sorted_vals: list[float], q: float) -> float:
    if not sorted_vals:
        return 0.0
    pos = q * (len(sorted_vals) - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return sorted_vals[lo]
    return sorted_vals[lo] + (pos - lo) * (sorted_vals[hi] - sorted_vals[lo])


def column_moments(vals: list[float]) -> dict:
    n = len(vals)
    if n == 0:
        return {"n": 0}
    s_vals = sorted(vals)
    mean_v = sum(vals) / n
    var_sample = sum((x - mean_v) ** 2 for x in vals) / max(1, n - 1)
    std_sample = math.sqrt(var_sample)
    if std_sample > 1e-15:
        m3 = sum(((x - mean_v) / std_sample) ** 3 for x in vals) / n
        m4 = sum(((x - mean_v) / std_sample) ** 4 for x in vals) / n - 3.0
    else:
        m3, m4 = 0.0, 0.0

    return {
        "n": n,
        "mean": round(mean_v, 6),
        "std": round(std_sample, 6),
        "variance": round(var_sample, 6),
        "min": round(s_vals[0], 6),
        "p25": round(quantile(s_vals, 0.25), 6),
        "median_p50": round(quantile(s_vals, 0.50), 6),
        "p75": round(quantile(s_vals, 0.75), 6),
        "max": round(s_vals[-1], 6),
        "iqr": round(quantile(s_vals, 0.75) - quantile(s_vals, 0.25), 6),
        "skewness": round(m3, 6),
        "excess_kurtosis": round(m4, 6),
    }


def get_q_dir(q_num: int) -> str:
    prefix = f"q{q_num}_"
    for entry in sorted(os.listdir(_ROOT)):
        full = os.path.join(_ROOT, entry)
        if os.path.isdir(full) and entry.lower().startswith(prefix):
            return full
    target = os.path.join(_ROOT, DEFAULT_Q_DIRS[q_num])
    os.makedirs(target, exist_ok=True)
    return target


def main() -> None:
    q9_out = os.path.join(get_q_dir(9), "outputs")
    panel_path = os.path.join(q9_out, "q9_master_167_semiconductor_panel.csv")
    if not os.path.exists(panel_path):
        print("Missing q9_master_167_semiconductor_panel.csv")
        return

    with open(panel_path, encoding="utf-8-sig", errors="replace") as f:
        rows = list(csv.DictReader(f))

    numeric_cols = [
        "tier_score",
        "rank_momentum",
        "close",
        "market_cap_b",
        "volume",
        "log_volume",
        "roe_pct",
        "pe_ratio",
        "earnings_yield",
        "daily_return",
        "return_volatility",
        "proxy_debt_valuation_load",
        "proxy_estimate_reaction_shock",
        "proxy_pbr_book_multiple",
    ]

    moments_table = []
    moments_map = {}
    for col in numeric_cols:
        vals = [v for v in (to_float(r.get(col)) for r in rows) if v is not None]
        st = column_moments(vals)
        moments_map[col] = st
        moments_table.append({"variable": col, **st})

    q_audit = []
    for q_num in range(1, 10):
        out_sub = os.path.join(get_q_dir(q_num), "outputs")
        pfx = f"q{q_num}"
        json_p = os.path.join(out_sub, f"{pfx}_econometric_results.json")
        csv_p = os.path.join(out_sub, f"{pfx}_ols_table.csv")
        svgs = [fn for fn in os.listdir(out_sub) if fn.endswith(".svg")] if os.path.isdir(out_sub) else []
        rel_count = 0
        if os.path.exists(json_p):
            with open(json_p, encoding="utf-8") as f:
                jobj = json.load(f)
            rel_count = len(jobj.get("regression_and_correlation_results") or [])
        q_audit.append({
            "question": pfx.upper(),
            "n_firms": len(rows),
            "relationships_count": rel_count,
            "svg_charts_count": len(svgs),
            "json_exists": os.path.exists(json_p),
            "csv_exists": os.path.exists(csv_p),
        })

    moments_csv = os.path.join(q9_out, "q9_167_full_panel_moments.csv")
    with open(moments_csv, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["variable", "n", "mean", "std", "variance", "min", "p25", "median_p50", "p75", "max", "iqr", "skewness", "excess_kurtosis"],
        )
        w.writeheader()
        w.writerows(moments_table)

    final_bundle = {
        "panel_sample_size_n": len(rows),
        "numeric_variables_count": len(numeric_cols),
        "panel_moments_by_variable": moments_map,
        "q1_to_q9_completion_audit": q_audit,
    }
    final_json = os.path.join(q9_out, "q9_167_final_numerical_completion.json")
    with open(final_json, "w", encoding="utf-8") as f:
        json.dump(final_bundle, f, indent=2, ensure_ascii=False)

    # Embed final moments & Q1-Q9 audit into every Q1-Q9 JSON and report.md
    updated_files = [
        os.path.relpath(moments_csv, _ROOT),
        os.path.relpath(final_json, _ROOT),
    ]
    for q_num in range(1, 10):
        out_sub = os.path.join(get_q_dir(q_num), "outputs")
        pfx = f"q{q_num}"
        json_p = os.path.join(out_sub, f"{pfx}_econometric_results.json")
        md_p = os.path.join(out_sub, f"{pfx}_report.md")

        if os.path.exists(json_p):
            with open(json_p, encoding="utf-8") as f:
                jobj = json.load(f)
            jobj["final_panel_moments_n167"] = moments_map
            jobj["q1_to_q9_completion_audit"] = q_audit
            with open(json_p, "w", encoding="utf-8") as f:
                json.dump(jobj, f, indent=2, ensure_ascii=False)
            updated_files.append(os.path.relpath(json_p, _ROOT))

        if os.path.exists(md_p):
            with open(md_p, encoding="utf-8") as f:
                md_txt = f.read()
            if "## Final Panel Moments & Completion Audit (N=167)" not in md_txt:
                sec = [
                    "",
                    "## Final Panel Moments & Completion Audit (N=167)",
                    "",
                    "| Variable | N | Mean | Std | Median | IQR | Skewness | Excess Kurtosis |",
                    "|---|---:|---:|---:|---:|---:|---:|---:|",
                ]
                for m in moments_table:
                    sec.append(
                        f"| {m['variable']} | {m['n']} | {m['mean']} | {m['std']} | {m['median_p50']} | "
                        f"{m['iqr']} | {m['skewness']} | {m['excess_kurtosis']} |"
                    )
                sec.extend(["", "### Q1-Q9 Completion Summary"])
                for qa in q_audit:
                    sec.append(f"- **{qa['question']}**: N={qa['n_firms']}, pairs={qa['relationships_count']}, svgs={qa['svg_charts_count']}")
                with open(md_p, "w", encoding="utf-8") as f:
                    f.write(md_txt.rstrip() + "\n" + "\n".join(sec) + "\n")
                updated_files.append(os.path.relpath(md_p, _ROOT))

    # Embed final panel moments table into root README.md
    readme_p = os.path.join(_ROOT, "README.md")
    if os.path.exists(readme_p):
        with open(readme_p, encoding="utf-8") as f:
            rmd = f.read()
        if "## Final Panel Distribution Moments (N=167)" not in rmd:
            rsec = [
                "",
                "## Final Panel Distribution Moments (N=167)",
                "",
                "| Variable | N | Mean | Std | Median | IQR | Skewness | Excess Kurtosis |",
                "|---|---:|---:|---:|---:|---:|---:|---:|",
            ]
            for m in moments_table:
                rsec.append(
                    f"| {m['variable']} | {m['n']} | {m['mean']} | {m['std']} | {m['median_p50']} | "
                    f"{m['iqr']} | {m['skewness']} | {m['excess_kurtosis']} |"
                )
            with open(readme_p, "w", encoding="utf-8") as f:
                f.write(rmd.rstrip() + "\n" + "\n".join(rsec) + "\n")
            updated_files.append("README.md")

    print(f"Embedded final N=167 panel moments and Q1-Q9 audit into {len(updated_files)} files.")
    for uf in updated_files:
        print(" ", uf)

    push_to_github("Embed final N=167 panel moments and Q1-Q9 audit across all outputs and README")


if __name__ == "__main__":
    main()
