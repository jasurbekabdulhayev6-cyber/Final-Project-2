import subprocess
import sys


def push_to_github(message: str):
    cmds = [
        ["git", "add", "."],
        ["git", "commit", "-m", message],
        ["git", "push", "-u", "origin", "main"],
    ]
    for cmd in cmds:
        res = subprocess.run(cmd, capture_output=True, text=True)
        out = (res.stdout or "") + (res.stderr or "")
        if "nothing to commit" in out.lower() or "no changes added to commit" in out.lower():
            print("Git: yangi o'zgarish yo'q, commit o'tkazib yuborildi.")
            continue
        if res.returncode != 0:
            print(f"Git ogohlantirish ({' '.join(cmd)}): {out.strip()}")
        else:
            print(f"Git bajarildi: {' '.join(cmd)}")


if __name__ == "__main__":
    msg = " ".join(sys.argv[1:]).strip() or "Update Semiconductors analysis"
    push_to_github(msg)
