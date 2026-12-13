import os
import re
import shutil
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

KEEP_AT_ROOT = {"sync_github.py", "readme.md", ".gitignore", ".git"}


def get_q_folder(q_num: int) -> str:
    prefix = f"q{q_num}_"
    for entry in sorted(os.listdir(_ROOT)):
        full = os.path.join(_ROOT, entry)
        if os.path.isdir(full) and entry.lower().startswith(prefix):
            return full
    target = os.path.join(_ROOT, DEFAULT_Q_DIRS[q_num])
    os.makedirs(target, exist_ok=True)
    return target


def detect_q_num(filename: str) -> int | None:
    low = filename.lower()
    m = re.search(r"(?:^|[_-])q([1-9])(?:[_.-]|$)", low)
    if m:
        return int(m.group(1))
    if "semi_diff" in low:
        return 3
    if "all_companies" in low:
        return 2
    return None


def main() -> None:
    moved = []
    for entry in sorted(os.listdir(_ROOT)):
        low = entry.lower()
        if low in KEEP_AT_ROOT or entry.startswith("."):
            continue
        src = os.path.join(_ROOT, entry)
        if not os.path.isfile(src):
            continue
        q_num = detect_q_num(entry)
        if q_num is not None:
            dest_dir = os.path.join(get_q_folder(q_num), "scripts")
            os.makedirs(dest_dir, exist_ok=True)
            dst = os.path.join(dest_dir, entry)
            if os.path.abspath(src) != os.path.abspath(dst):
                shutil.move(src, dst)
                moved.append((entry, os.path.relpath(dst, _ROOT)))

    # Ensure every Q1..Q9 folder has its outputs directory present
    for q_num in range(1, 10):
        q_dir = get_q_folder(q_num)
        os.makedirs(os.path.join(q_dir, "outputs"), exist_ok=True)

    print(f"Moved {len(moved)} question-specific files into their own folders:")
    for old_name, new_rel in moved:
        print(f"  {old_name} -> {new_rel}")

    push_to_github("Organize Q1-Q9 scripts and outputs into each question's own folder")


if __name__ == "__main__":
    main()
