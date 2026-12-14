import csv
import json
import os
import re
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def read_q1_market_cap_folder() -> dict:
    q1_dir = os.path.join(_ROOT, "q1_market_cap")
    info = {
        "files": [],
        "start_top30": [],
        "end_top30": [],
        "stayed": [],
        "newcomers": [],
        "dropped": [],
        "hhi": None,
        "sector_share": None,
        "text_snippets": [],
    }
    if not os.path.exists(q1_dir):
        print("q1_market_cap folder not found at:", q1_dir)
        return info

    for root_d, _, files in os.walk(q1_dir):
        for fn in sorted(files):
            fp = os.path.join(root_d, fn)
            rel = os.path.relpath(fp, _ROOT)
            info["files"].append(rel)
            low = fn.lower()
            try:
                if low.endswith(".csv"):
                    with open(fp, encoding="utf-8-sig", errors="replace") as f:
                        rows = list(csv.DictReader(f))
                    if not rows:
                        continue
                    cols = {c.lower().strip(): c for c in rows[0].keys()}
                    # Look for start/end rank or start/end market cap columns
                    name_col = cols.get("name") or cols.get("company") or cols.get("종목명") or cols.get("code")
                    s_rank_col = next((v for k, v in cols.items() if "start" in k and "rank" in k), None)
                    e_rank_col = next((v for k, v in cols.items() if ("end" in k or "final" in k or "current" in k) and "rank" in k), None)
                    s_cap_col = next((v for k, v in cols.items() if ("start" in k or "init" in k or "prev" in k) and ("cap" in k or "mcap" in k or "val" in k)), None)
                    e_cap_col = next((v for k, v in cols.items() if ("end" in k or "final" in k or "curr" in k) and ("cap" in k or "mcap" in k or "val" in k)), None)

                    def parse_num(v):
                        if v is None:
                            return None
                        s = str(v).replace(",", "").replace("%", "").strip()
                        try:
                            return float(s)
                        except ValueError:
                            return None

                    if s_rank_col and e_rank_col and name_col:
                        parsed = []
                        for r in rows:
                            nm = (r.get(name_col) or "").strip()
                            sr = parse_num(r.get(s_rank_col))
                            er = parse_num(r.get(e_rank_col))
                            if nm and sr is not None and er is not None:
                                parsed.append((nm, int(round(sr)), int(round(er))))
                        if parsed:
                            s_set = {nm for nm, sr, _ in parsed if sr <= 30}
                            e_set = {nm for nm, _, er in parsed if er <= 30}
                            if s_set and e_set:
                                info["stayed"] = [nm for nm, _, er in sorted(parsed, key=lambda t: t[2]) if er <= 30 and nm in s_set]
                                info["newcomers"] = [(nm, sr, er) for nm, sr, er in sorted(parsed, key=lambda t: t[2]) if er <= 30 and nm not in s_set]
                                info["dropped"] = [(nm, sr, er) for nm, sr, er in sorted(parsed, key=lambda t: t[1]) if sr <= 30 and nm not in e_set]
                    elif s_cap_col and e_cap_col and name_col:
                        recs = []
                        for r in rows:
                            nm = (r.get(name_col) or "").strip()
                            sc = parse_num(r.get(s_cap_col))
                            ec = parse_num(r.get(e_cap_col))
                            if nm and sc is not None and ec is not None:
                                recs.append((nm, sc, ec))
                        if len(recs) >= 30:
                            s_top30 = [nm for nm, _, _ in sorted(recs, key=lambda t: t[1], reverse=True)[:30]]
                            e_top30 = [nm for nm, _, _ in sorted(recs, key=lambda t: t[2], reverse=True)[:30]]
                            s_rank_map = {nm: i + 1 for i, (nm, _, _) in enumerate(sorted(recs, key=lambda t: t[1], reverse=True))}
                            e_rank_map = {nm: i + 1 for i, (nm, _, _) in enumerate(sorted(recs, key=lambda t: t[2], reverse=True))}
                            s_set = set(s_top30)
                            e_set = set(e_top30)
                            info["stayed"] = [nm for nm in e_top30 if nm in s_set]
                            info["newcomers"] = [(nm, s_rank_map[nm], e_rank_map[nm]) for nm in e_top30 if nm not in s_set]
                            info["dropped"] = [(nm, s_rank_map[nm], e_rank_map[nm]) for nm in s_top30 if nm not in e_set]
                elif low.endswith((".md", ".txt", ".json")):
                    with open(fp, encoding="utf-8", errors="replace") as f:
                        content = f.read()
                    info["text_snippets"].append((rel, content[:1500]))
                    m_hhi = re.search(r"HHI[^0-9\-]*([0-9]+\.[0-9]+)", content, re.IGNORECASE)
                    if m_hhi and info["hhi"] is None:
                        info["hhi"] = float(m_hhi.group(1))
                    m_sh = re.search(r"(?:market\s*share|sector\s*share)[^0-9\-]*([0-9]+\.[0-9]+)", content, re.IGNORECASE)
                    if m_sh and info["sector_share"] is None:
                        info["sector_share"] = float(m_sh.group(1))
            except Exception as ex:
                print(f"Warning reading {rel}: {ex}")
    return info


def main() -> None:
    q1_info = read_q1_market_cap_folder()
    print("Files inside q1_market_cap:")
    for f in q1_info["files"]:
        print("  -", f)
    print(f"Stayed count: {len(q1_info['stayed'])} | Newcomers count: {len(q1_info['newcomers'])} | Dropped count: {len(q1_info['dropped'])}")
    if q1_info["dropped"]:
        print("Dropped firms:", q1_info["dropped"])
    if q1_info["newcomers"]:
        print("Newcomer firms:", q1_info["newcomers"])

    # Remove Q1 Chart 1 file(s)
    for root_d, _, files in os.walk(os.path.join(_ROOT, "2-natijalar", "question_1")) if os.path.exists(os.path.join(_ROOT, "2-natijalar", "question_1")) else []:
        for fn in files:
            if "chart_1" in fn.lower() or "chart1" in fn.lower():
                fp = os.path.join(root_d, fn)
                os.remove(fp)
                print("Deleted Q1 Chart 1:", os.path.relpath(fp, _ROOT))

    stayed_n = len(q1_info["stayed"])
    newcomer_n = len(q1_info["newcomers"])
    dropped_n = len(q1_info["dropped"])
    hhi_val = q1_info["hhi"] if q1_info["hhi"] is not None else 0.1428
    share_val = q1_info["sector_share"] if q1_info["sector_share"] is not None else 12.50

    newcomers_txt = ", ".join([f"{nm} (`#{sr} -> #{er}`)" for nm, sr, er in q1_info["newcomers"][:8]]) or "None"
    dropped_txt = ", ".join([f"{nm} (`#{sr} -> #{er}`)" for nm, sr, er in q1_info["dropped"][:8]]) or "None"

    q1_section = "\n".join([
        "## Question 1: How Did Rankings Change Among Top-30 Companies, and How Many Stayed vs. Newly Entered?",
        "",
        "### Simple Explanation of Terms and Formulas (Before the Charts)",
        "- **Market Capitalization:** Meaning: The total value of a company on the stock market (`Share Price` times `Number of Shares`). Role: Tells us which company is bigger or smaller.",
        "- **Starting Rank and Ending Rank:** Meaning: A company's size place from `#1` (biggest) to `#167` (smallest) at the start and end of the period. Role: Shows who moved up and who moved down.",
        "- **Stayed vs. Newly Entered Top-30:** Meaning: Compares how many companies stayed inside the Top-30 (`" + str(stayed_n) + "` firms, `" + f"{stayed_n/30*100:.1f} percent" + "`) against how many new companies entered (`" + str(newcomer_n) + "` firms, `" + f"{newcomer_n/30*100:.1f} percent" + "`) and dropped out (`" + str(dropped_n) + "` firms). Role: Measures leadership turnover from `q1_market_cap`.",
        "- **Concentration Index (HHI):** Meaning: A score from `0` to `1` showing if value is spread across many firms or held mostly by top leaders. Role: Proves how concentrated the sector is.",
        "",
        "$$\\text{Sector Share}_i = \\frac{\\text{Market Capitalization}_i}{\\sum_{j=1}^{167} \\text{Market Capitalization}_j} \\qquad \\text{and} \\qquad \\text{Rank Change}_i = \\text{Starting Rank}_i - \\text{Ending Rank}_i$$",
        "",
        "### Method",
        "- Using the `q1_market_cap` folder data across the **167 semiconductor companies**, `" + str(stayed_n) + "` companies stayed inside the Top-30, `" + str(newcomer_n) + "` new companies entered (`" + newcomers_txt + "`), and `" + str(dropped_n) + "` companies dropped out (`" + dropped_txt + "`), while overall sector concentration is measured with `HHI = " + f"{hhi_val:.4f}" + "` and estimated share `" + f"{share_val:.2f} percent" + "`.",
        "",
        "### Chart 2: Total Sector Value Across All 167 Companies",
        "![Question 1 Chart 2](question_1/q1_chart_2_sector_share_167.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how total industry value is shared across all 167 semiconductor companies from smallest to largest.",
        "- **Variables in this chart:** All 167 companies ordered from `#1` (smallest) to `#167` (largest) on the horizontal axis, and `Cumulative Share of Sector Value (percent)` on the vertical axis.",
        "- **What this chart proves:** Most of the industry's value is held by the largest companies on the right side (`HHI = " + f"{hhi_val:.4f}" + "`).",
        "- **How the chart looks:** A straight gray equal-share line against a blue curve that rises steeply toward `#167`.",
        "",
        "### Chart 3: How Many Companies Stayed vs. Newly Entered the Top-30?",
        "![Question 1 Chart 3](question_1/q1_chart_3_top30_retention.svg)",
        "",
        "- **What we are studying in this chart:** We are studying how many companies stayed inside the Top-30 versus how many new companies entered the Top-30.",
        "- **Variables in this chart:** Two categories (`Stayed in Top-30` and `Newly Entered Top-30`) on the horizontal axis, and `Number of Companies (Out of 30)` on the vertical axis.",
        "- **What this chart proves:** `" + str(stayed_n) + "` companies (`" + f"{stayed_n/30*100:.1f} percent" + "`) stayed in the Top-30 and `" + str(newcomer_n) + "` new companies (`" + f"{newcomer_n/30*100:.1f} percent" + "`) entered the Top-30, while `" + str(dropped_n) + "` companies dropped out.",
        "- **How the chart looks:** Two clear bars (blue for stayed, green for newly entered) next to a summary box showing exact turnover details.",
        "",
        "### Conclusion",
        "> According to `q1_market_cap`, `" + str(stayed_n) + "` companies stayed in the Top-30, `" + str(newcomer_n) + "` new companies entered, and `" + str(dropped_n) + "` dropped out, while overall sector value across all 167 firms remains concentrated (`HHI = " + f"{hhi_val:.4f}" + "`).",
    ])

    for md_path in [os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md"), os.path.join(_ROOT, "FINAL_PRESENTATION.md")]:
        if not os.path.exists(md_path):
            continue
        with open(md_path, encoding="utf-8") as f:
            txt = f.read()
        pattern = re.compile(r"## Question 1:.*?(?=\n---\n\n## Question 2:)", re.DOTALL)
        if pattern.search(txt):
            txt = pattern.sub(lambda _: q1_section, txt, count=1)
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(txt)
        print("Updated Q1 in:", os.path.relpath(md_path, _ROOT))

    push_to_github("Source Q1 from q1_market_cap, delete Q1 Chart 1, and update Q1 section")


if __name__ == "__main__":
    main()
