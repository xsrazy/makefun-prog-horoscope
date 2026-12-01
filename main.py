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


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)
    os.chmod(path, 0o644)
    print(HOROSCOPE)


if __name__ == "__main__":
    main()
