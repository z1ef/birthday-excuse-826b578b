"""The Funniest One-Line Excuse for Forgetting a Birthday.

Program/v1 entry: writes exactly one line to /output/entry.txt.
"""

import os

LINE = (
    "I bought your cake with your name spelled right, practiced shouting "
    "'Surprise!' in the bathroom mirror, and celebrated so hard in my "
    "head that the actual day slipped by uninvited."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
