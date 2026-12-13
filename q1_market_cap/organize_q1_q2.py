import os
import shutil
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def move_related_files(target_dir, keywords, keep_names=None):
    keep_names = set(keep_names or [])
    os.makedirs(target_dir, exist_ok=True)
    moved = []

    for entry in os.listdir("."):
        if entry in {".git", "__pycache__", "q1_market_cap", "q2_sector_return_gap", "q3_cross_sector_correlation"}:
            continue
        if entry in keep_names or not os.path.isfile(entry):
            continue
        low = entry.lower()
        if any(k in low for k in keywords):
            dst = os.path.join(target_dir, entry)
            shutil.move(entry, dst)
            moved.append((entry, dst))
    return moved


def main():
    q1_moved = move_related_files("q1_market_cap", ["q1"])
    q2_moved = move_related_files("q2_sector_return_gap", ["q2"])

    print("Q1 papkasiga joylangan fayllar:", [m[0] for m in q1_moved])
    print("Q2 papkasiga joylangan fayllar:", [m[0] for m in q2_moved])

    if q1_moved or q2_moved:
        push_to_github("Move root Q1 and Q2 files into their respective folders")
    else:
        print("Ildiz papkada ko'chiriladigan alohida Q1/Q2 fayllar topilmadi.")


if __name__ == "__main__":
    main()
