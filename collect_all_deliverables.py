import json
import os
import shutil
import urllib.parse
import urllib.request

_ROOT = os.path.abspath(os.path.dirname(__file__))
DEST_DIR = os.path.join(os.path.expanduser("~"), "Desktop", "Final_Project_Package")
REPO_API = "https://api.github.com/repos/jasurbekabdulhayev6-cyber/Final-Project-2/git/trees/main?recursive=1"
RAW_BASE = "https://raw.githubusercontent.com/jasurbekabdulhayev6-cyber/Final-Project-2/main/"

Q_PREFIXES = (
    "q1_", "q2_", "q3_", "q4_", "q5_", "q6_", "q7_", "q8_", "q9_",
    "question_1", "question_2", "question_3", "question_4", "question_5",
    "question_6", "question_7", "question_8", "question_9",
)


def is_target_relpath(rel_posix: str) -> bool:
    low = rel_posix.lower().strip("/")
    if not low or low.startswith(".git/"):
        return False
    parts = low.split("/")
    base = parts[-1]

    # 1. All files inside 2-natijalar
    if low == "2-natijalar" or low.startswith("2-natijalar/"):
        return True

    # 2. Any file or folder belonging to Q1..Q9
    if any(p.startswith(Q_PREFIXES) for p in parts):
        return True

    # 3. Any defects log file
    if "defect" in low:
        return True

    # 4. Any FINAL_PRESENTATION file
    if base == "final_presentation.md" or "final_presentation" in base:
        return True

    return False


def copy_local_files(dest_root: str) -> set[str]:
    copied: set[str] = set()
    for cur_d, _, files in os.walk(_ROOT):
        if ".git" in cur_d:
            continue
        for fn in files:
            src_fp = os.path.join(cur_d, fn)
            rel_posix = os.path.relpath(src_fp, _ROOT).replace("\\", "/")
            if is_target_relpath(rel_posix):
                dst_fp = os.path.join(dest_root, rel_posix.replace("/", os.sep))
                if os.path.abspath(src_fp) == os.path.abspath(dst_fp):
                    continue
                os.makedirs(os.path.dirname(dst_fp), exist_ok=True)
                shutil.copy2(src_fp, dst_fp)
                copied.add(rel_posix.lower())
    return copied


def fetch_missing_from_github(dest_root: str, already_copied: set[str]) -> int:
    downloaded = 0
    try:
        req = urllib.request.Request(REPO_API, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
        for node in data.get("tree", []):
            if node.get("type") != "blob":
                continue
            path_posix = (node.get("path") or "").strip("/")
            if not path_posix or path_posix.lower() in already_copied:
                continue
            if is_target_relpath(path_posix):
                encoded_path = "/".join(urllib.parse.quote(seg) for seg in path_posix.split("/"))
                url = RAW_BASE + encoded_path
                dst_fp = os.path.join(dest_root, path_posix.replace("/", os.sep))
                os.makedirs(os.path.dirname(dst_fp), exist_ok=True)
                with urllib.request.urlopen(url, timeout=25) as r_file:
                    with open(dst_fp, "wb") as out_f:
                        out_f.write(r_file.read())
                downloaded += 1
    except Exception as exc:
        print(f"GitHub fallback note: {exc}")
    return downloaded


def main() -> None:
    os.makedirs(DEST_DIR, exist_ok=True)
    copied = copy_local_files(DEST_DIR)
    downloaded = fetch_missing_from_github(DEST_DIR, copied)

    natijalar_dir = os.path.join(DEST_DIR, "2-natijalar")
    natijalar_count = sum(len(files) for _, _, files in os.walk(natijalar_dir)) if os.path.exists(natijalar_dir) else 0
    total_count = sum(len(files) for _, _, files in os.walk(DEST_DIR))

    print(f"Tayyor! Papka: {DEST_DIR}")
    print(f"2-natijalar ichidagi fayllar: {natijalar_count} ta | Jami yuklangan fayllar: {total_count} ta")
    print(f"(Lokaldan: {len(copied)} ta | GitHub'dan qo'shimcha: {downloaded} ta)")


if __name__ == "__main__":
    main()
