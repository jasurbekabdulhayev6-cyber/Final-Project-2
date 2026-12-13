import csv
import json
import math
import os
import random
import statistics
import sys

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def find_q1_csv(base_dirs):
    candidates = []
    for b in base_dirs:
        if not os.path.exists(b):
            continue
        for root, _, files in os.walk(b):
            for fn in files:
                if fn.lower().endswith(".csv") and "q1" in fn.lower():
                    full = os.path.join(root, fn)
                    candidates.append((os.path.getsize(full), full))
    candidates.sort(reverse=True)
    return candidates[0][1] if candidates else None


def parse_float(val):
    if val is None:
        return None
    s = str(val).strip().replace(",", "")
    if s == "" or s.lower() in {"nan", "none", "null", "-", "inf", "-inf"}:
        return None
    try:
        x = float(s)
        return x if math.isfinite(x) else None
    except ValueError:
        return None


def is_semiconductor(row):
    text = " ".join(str(v or "") for v in row.values()).lower()
    return ("semiconductor" in text) or ("반도체" in text)


def is_common_stock(code_str):
    c = "".join(ch for ch in str(code_str or "").strip() if ch.isdigit())
    return len(c) == 6 and c.endswith("0")


def write_csv(path, fieldnames, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main():
    search_roots = [
        r"C:\Users\ABDURASUL_PC\Final-Project-2",
        r"C:\Users\ABDURASUL_PC\Final-Project-GitHub",
        r"C:\Users\ABDURASUL_PC\stat-consulting-final",
        r"C:\Users\ABDURASUL_PC\Final-Project",
        ".",
    ]
    input_path = find_q1_csv(search_roots)
    outdir = "q1_market_cap/outputs"
    os.makedirs(outdir, exist_ok=True)

    if not input_path:
        print("Q1 CSV fayl topilmadi.")
        return

    with open(input_path, encoding="utf-8-sig", errors="replace") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    semi_all = []
    semi_common = []
    for r in rows:
        if not is_semiconductor(r):
            continue
        semi_all.append(r)
        code = str(r.get("stock_code", "") or r.get("code", "")).strip()
        if is_common_stock(code):
            semi_common.append(r)

    def build_records(src_rows):
        recs = []
        for idx, r in enumerate(src_rows):
            code = str(r.get("stock_code", "") or r.get("code", "")).strip()
            name = str(r.get("company_name_en", "") or r.get("name_en", "") or r.get("name", "") or code).strip()
            sector = str(r.get("sector_end", "") or r.get("sector_en", "") or r.get("sector", "")).strip()
            rs = parse_float(r.get("rank_start"))
            re_ = parse_float(r.get("rank_end"))
            rg = parse_float(r.get("rank_gain"))
            cap_e = parse_float(r.get("mcap_end"))
            recs.append(
                {
                    "idx": idx,
                    "code": code,
                    "name": name,
                    "sector": sector,
                    "rank_start": rs,
                    "rank_end": re_,
                    "rank_gain": rg,
                    "mcap_end": cap_e,
                }
            )
        return recs

    recs = build_records(semi_common if semi_common else semi_all)

    # Sektor ichida boshlang'ich va yakuniy reyting (agar umumiy bozor reytingi mavjud bo'lsa, uni ham saqlaymiz)
    start_sorted = sorted([x for x in recs if x["rank_start"] is not None], key=lambda x: x["rank_start"])
    end_sorted = sorted([x for x in recs if x["rank_end"] is not None], key=lambda x: x["rank_end"])

    # Agar rank_start/rank_end bo'sh bo'lsa, mcap_end bo'yicha tartiblaymiz
    if not end_sorted:
        end_sorted = sorted([x for x in recs if x["mcap_end"] is not None], key=lambda x: -x["mcap_end"])
        for i, x in enumerate(end_sorted, start=1):
            x["rank_end"] = float(i)

    sector_rank_start = {x["code"]: i for i, x in enumerate(start_sorted, start=1)}
    sector_rank_end = {x["code"]: i for i, x in enumerate(end_sorted, start=1)}

    both_rows = []
    for x in recs:
        c = x["code"]
        srs = sector_rank_start.get(c)
        sre = sector_rank_end.get(c)
        log2_move = round(math.log2(srs / sre), 4) if (srs and sre and srs > 0 and sre > 0) else ""
        both_rows.append(
            {
                "code": c,
                "name": x["name"],
                "sector": x["sector"],
                "market_rank_start": x["rank_start"] if x["rank_start"] is not None else "",
                "market_rank_end": x["rank_end"] if x["rank_end"] is not None else "",
                "rank_gain_raw": x["rank_gain"] if x["rank_gain"] is not None else "",
                "sector_rank_start": srs if srs is not None else "",
                "sector_rank_end": sre if sre is not None else "",
                "sector_log2_rank_move": log2_move,
                "mcap_end": x["mcap_end"] if x["mcap_end"] is not None else "",
            }
        )
    write_csv(
        os.path.join(outdir, "q1_2_both.csv"),
        [
            "code",
            "name",
            "sector",
            "market_rank_start",
            "market_rank_end",
            "rank_gain_raw",
            "sector_rank_start",
            "sector_rank_end",
            "sector_log2_rank_move",
            "mcap_end",
        ],
        both_rows,
    )

    top30_s = {c for c, rk in sector_rank_start.items() if rk <= 30}
    top30_e = {c for c, rk in sector_rank_end.items() if rk <= 30}
    stayed = sorted(top30_s & top30_e, key=lambda c: sector_rank_end[c])
    entered = sorted(top30_e - top30_s, key=lambda c: sector_rank_end[c])
    dropped = sorted(top30_s - top30_e, key=lambda c: sector_rank_start[c])

    name_map = {x["code"]: x["name"] for x in recs}
    write_csv(
        os.path.join(outdir, "q1_3a_new.csv"),
        ["code", "name", "sector_rank_start", "sector_rank_end"],
        [
            {
                "code": c,
                "name": name_map.get(c, c),
                "sector_rank_start": sector_rank_start.get(c, ""),
                "sector_rank_end": sector_rank_end[c],
            }
            for c in entered
        ],
    )
    write_csv(
        os.path.join(outdir, "q1_3a_out.csv"),
        ["code", "name", "sector_rank_start", "sector_rank_end"],
        [
            {
                "code": c,
                "name": name_map.get(c, c),
                "sector_rank_start": sector_rank_start[c],
                "sector_rank_end": sector_rank_end.get(c, ""),
            }
            for c in dropped
        ],
    )

    # Tasodifiy bazaviy model (permutation baseline) mcap_end asosida
    valid_caps = [x["mcap_end"] for x in recs if x["mcap_end"] is not None and x["mcap_end"] > 0]
    valid_codes = [x["code"] for x in recs if x["mcap_end"] is not None and x["mcap_end"] > 0]
    baseline = {"note": "mcap_end yetarli emas"}
    if len(valid_caps) >= 5:
        log_caps = [math.log(v) for v in valid_caps]
        # Boshlang'ich qiymatga o'sish qo'shish o'rniga yakuniy qiymat taqsimoti bo'yicha 1000 marta aralashtirish simulyatsiyasi
        top_n = min(30, len(valid_codes))
        obs_top = set(c for c, _ in sorted(zip(valid_codes, log_caps), key=lambda kv: -kv[1])[:top_n])
        rng = random.Random(42)
        overlaps = []
        for _ in range(1000):
            perm_caps = log_caps[:]
            rng.shuffle(perm_caps)
            sim_top = set(c for c, _ in sorted(zip(valid_codes, perm_caps), key=lambda kv: -kv[1])[:top_n])
            overlaps.append(len(obs_top & sim_top))
        overlaps_sorted = sorted(overlaps)
        baseline = {
            "n_stocks": len(valid_codes),
            "top_n": top_n,
            "sim_mean_overlap": round(statistics.mean(overlaps), 2),
            "sim_p05": overlaps_sorted[int(0.05 * (len(overlaps_sorted) - 1))],
            "sim_p95": overlaps_sorted[int(0.95 * (len(overlaps_sorted) - 1))],
        }

    # Sezgirlik (Top 10, 30, 50 bo'yicha)
    sens_rows = []
    for tn in [10, 30, 50]:
        ts = {c for c, rk in sector_rank_start.items() if rk <= tn}
        te = {c for c, rk in sector_rank_end.items() if rk <= tn}
        sens_rows.append(
            {
                "top_n": tn,
                "stayed_count": len(ts & te),
                "entered_count": len(te - ts),
                "dropped_count": len(ts - te),
            }
        )
    write_csv(
        os.path.join(outdir, "q1_5_sensitivity.csv"),
        ["top_n", "stayed_count", "entered_count", "dropped_count"],
        sens_rows,
    )

    moves = [
        math.log2(sector_rank_start[c] / sector_rank_end[c])
        for c in stayed
        if sector_rank_start.get(c) and sector_rank_end.get(c)
    ]
    summary = {
        "file_used": input_path,
        "sector": "Semiconductors and semiconductor equipment",
        "total_rows_in_file": len(rows),
        "semiconductor_rows_all": len(semi_all),
        "semiconductor_common_stocks": len(semi_common),
        "top30_stayed_count": len(stayed),
        "top30_entered_count": len(entered),
        "top30_dropped_count": len(dropped),
        "stayed_median_log2_move": round(statistics.median(moves), 4) if moves else None,
        "entered_list": [{"code": c, "name": name_map.get(c, c), "rank_end": sector_rank_end[c]} for c in entered],
        "dropped_list": [{"code": c, "name": name_map.get(c, c), "rank_start": sector_rank_start[c]} for c in dropped],
        "sensitivity_top_n": sens_rows,
        "baseline_check": baseline,
    }

    with open(os.path.join(outdir, "q1_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    push_to_github("Complete Q1 Semiconductors ranking analysis")


if __name__ == "__main__":
    main()
