import os
import re
import sys

_ROOT = os.path.abspath(os.path.dirname(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from sync_github import push_to_github


def remove_q1_table_from_md(md_path: str) -> None:
    if not os.path.exists(md_path):
        return
    with open(md_path, encoding="utf-8") as f:
        txt = f.read()

    # Remove the markdown table block inside Question 1
    cleaned = re.sub(
        r"\n### Top-10[^\n]*\n(?:\|[^\n]*\n)+",
        "\n",
        txt,
        count=1,
    )
    cleaned = re.sub(
        r"\n\| End Rank \|[^\n]*\n\| --- \|[^\n]*\n(?:\|[^\n]*\n)+",
        "\n",
        cleaned,
        count=1,
    )

    with open(md_path, "w", encoding="utf-8") as f:
        f.write(cleaned)
    print("Removed table from:", os.path.relpath(md_path, _ROOT))


def main() -> None:
    remove_q1_table_from_md(os.path.join(_ROOT, "2-natijalar", "FINAL_PRESENTATION.md"))
    remove_q1_table_from_md(os.path.join(_ROOT, "FINAL_PRESENTATION.md"))
    push_to_github("Remove Top-10 table from Question 1 and keep bar charts")


if __name__ == "__main__":
    main()
