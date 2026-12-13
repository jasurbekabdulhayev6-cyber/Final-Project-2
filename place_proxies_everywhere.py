import csv
import json
import math
import os
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github

COMP_CSV = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\all_kompany_information_codes\all_kompany_information_codes.csv"
TR_DIR = r"C:\Users\ABDURASUL_PC\Final-Project-GitHub\TOTAL RESULT"
FOCUS_SECTOR = "Semiconductors and semiconductor equipment"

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

PROXY_DEFINITIONS = {
    "proxy_debt_valuation_load": {
        "formula": "market_cap_b / max(1.0, pe_ratio)",
        "target_questions": ["Q8", "Q9"],
        "role": "Proxy leverage and valuation capital load across N=167 semiconductor firms",
    },
    "proxy_estimate_reaction_shock": {
        "formula": "daily_return * log10(max(10.0, abs(volume)))",
        "target_questions": ["Q7", "Q9"],
        "role": "Proxy earnings/estimate reaction shock scaled by trading liquidity across N=167 firms",
    },
    "proxy_pbr_book_multiple": {
        "formula": "market_cap_b / max(1.0, abs(roe_pct))",
        "target_questions": ["Q9"],
        "role": "Proxy Price-to-Book / valuation-to-profitability multiple across N=167 firms",
    },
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


def norm_code(val: object) -> str:
    if val is None:
        return ""
    s = str(val).strip()
    if s.endswith(".0"):
        s = s[:-2]
    return s.lstrip("0") or ("0" if s else "")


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
        print("Missing q9_master_167_semiconductor_panel.csv; run econometric builder first.")
        return

    with open(panel_path, encoding="utf-8-sig", errors="replace") as f:
        panel_rows = list(csv.DictReader(f))

    proxy_cols = list(PROXY_DEFINITIONS.keys())
    proxy_stats = {}
    for col in proxy_cols:
        vals = [v for v in (to_float(r.get(col)) for r in panel_rows) if v is not None]
        n = len(vals)
        mean_v = sum(vals) / n if n else 0.0
        std_v = math.sqrt(sum((x - mean_v) ** 2 for x in vals) / max(1, n - 1)) if n > 1 else 0.0
        proxy_stats[col] = {
            "n": n,
            "mean": round(mean_v, 6),
            "std": round(std_v, 6),
            "min": round(min(vals), 6) if vals else None,
            "max": round(max(vals), 6) if vals else None,
            **PROXY_DEFINITIONS[col],
        }

    # Write dedicated proxy registry file in Q9 outputs
    registry_path = os.path.join(q9_out, "q9_167_derived_proxies_registry.json")
    with open(registry_path, "w", encoding="utf-8") as f:
        json.dump(proxy_stats, f, indent=2, ensure_ascii=False)

    # Inject proxy metadata into Q7, Q8, and Q9 JSON and Markdown reports
    updated_targets = []
    for q_num in (7, 8, 9):
        out_sub = os.path.join(get_q_dir(q_num), "outputs")
        os.makedirs(out_sub, exist_ok=True)
        pfx = f"q{q_num}"

        json_p = os.path.join(out_sub, f"{pfx}_econometric_results.json")
        if os.path.exists(json_p):
            with open(json_p, encoding="utf-8") as f:
                obj = json.load(f)
            obj["derived_proxy_variables"] = proxy_stats
            with open(json_p, "w", encoding="utf-8") as f:
                json.dump(obj, f, indent=2, ensure_ascii=False)
            updated_targets.append(os.path.relpath(json_p, _ROOT))

        md_p = os.path.join(out_sub, f"{pfx}_report.md")
        if os.path.exists(md_p):
            with open(md_p, encoding="utf-8") as f:
                md_txt = f.read()
            if "## Derived Proxy Variables (N=167)" not in md_txt:
                sec = ["", "## Derived Proxy Variables (N=167)"]
                for col, st in proxy_stats.items():
                    sec.append(
                        f"- **{col}** (`{st['formula']}`): N={st['n']}, mean={st['mean']}, std={st['std']}, min={st['min']}, max={st['max']}"
                    )
                with open(md_p, "w", encoding="utf-8") as f:
                    f.write(md_txt.rstrip() + "\n" + "\n".join(sec) + "\n")
                updated_targets.append(os.path.relpath(md_p, _ROOT))

    # Append proxy definitions section to root README.md
    readme_p = os.path.join(_ROOT, "README.md")
    if os.path.exists(readme_p):
        with open(readme_p, encoding="utf-8") as f:
            rmd = f.read()
        if "## Derived Proxy Variables (N=167)" not in rmd:
            rsec = ["", "## Derived Proxy Variables (N=167)"]
            for col, st in proxy_stats.items():
                rsec.append(
                    f"- **{col}** (`{st['formula']}`): N={st['n']}, mean={st['mean']}, std={st['std']} — {st['role']}"
                )
            with open(readme_p, "w", encoding="utf-8") as f:
                f.write(rmd.rstrip() + "\n" + "\n".join(rsec) + "\n")
            updated_targets.append("README.md")

    print(f"Placed derived proxy registry and N=167 summary into {len(updated_targets)} target files:")
    for t in updated_targets:
        print(" ", t)

    push_to_github("Place derived N=167 proxy definitions and statistics across Q7-Q9 and README")


if __name__ == "__main__":
    main()
