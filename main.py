#!/usr/bin/env python3
"""One Line, 2027 — a single sharp sentence predicting Bitcoin in 2027.

Writes the entry line to /output/entry.txt (no trailing newline).
"""

import os

LINE = "By 2027, Bitcoin will pass $1,000,000, and the experts who called it a bubble will call it inevitable."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert LINE.strip(), "entry line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
