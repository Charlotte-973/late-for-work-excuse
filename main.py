#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single-line excuse for being late to work to /output/entry.txt
and prints the same line to stdout. Deterministic, stdlib only.
"""

import os

LINE = "Sorry I'm late \u2014 my toddler hid my car keys in the dog, and the dog refuses all comment."


def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
