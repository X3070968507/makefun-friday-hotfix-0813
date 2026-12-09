#!/usr/bin/env python3
"""Friday 5 PM Hotfix: The Sharpest One-Line Commit entry for make.fun.

Writes the entry line to /output/entry.txt.
"""

import os

ENTRY = "hotfix: revert the 'quick' cache change that gave every customer the same cart (yes, it's Friday 5pm)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
