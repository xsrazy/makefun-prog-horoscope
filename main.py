#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope - make.fun entry.

Writes the horoscope line to /output/entry.txt (one line, 130 characters).
Run: python3 main.py
"""

import os

HOROSCOPE = (
    "The moon enters your git history this week, where git blame reveals "
    "the author of the bug you have been hunting is you, from 2019."
)


OUTPUT_PATH = "/output/entry.txt"

# The bounty requires exactly one line of 130 characters.
EXPECTED_LENGTH = 130


def main():
    if len(HOROSCOPE) != EXPECTED_LENGTH or "\n" in HOROSCOPE:
        raise ValueError(
            f"horoscope must be a single line of {EXPECTED_LENGTH} characters, "
            f"got {len(HOROSCOPE)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    path = OUTPUT_PATH
    with open(path, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)
    os.chmod(path, 0o644)
    print(HOROSCOPE)


if __name__ == "__main__":
    main()
