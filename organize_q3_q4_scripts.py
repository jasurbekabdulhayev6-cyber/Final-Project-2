import os
import shutil
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def move_if_exists(src_name, dst_dir):
    src = os.path.join(_ROOT, src_name)
    if os.path.exists(src):
        os.makedirs(dst_dir, exist_ok=True)
        dst = os.path.join(dst_dir, src_name)
        shutil.move(src, dst)
        print(f"Ko'chirildi: {src_name} -> {os.path.relpath(dst, _ROOT)}")


def main():
    # Vaqtinchalik yordamchi skriptlarni o'chirish
    for tmp in ["scan_q3_q4_strays.py", "check_q4_sources.py", "parse_q4_details.py"]:
        p = os.path.join(_ROOT, tmp)
        if os.path.exists(p):
            os.remove(p)

    # Q3 va Q4 skriptlarini o'z papkalariga joylashtirish
    move_if_exists("rebuild_q3_clean.py", os.path.join(_ROOT, "q3_cross_sector_correlation"))
    move_if_exists("build_q4_final.py", os.path.join(_ROOT, "q4_volume_lead_follow"))

    push_to_github("Move rebuild_q3_clean.py and build_q4_final.py into their respective Q3 and Q4 folders")


if __name__ == "__main__":
    main()
