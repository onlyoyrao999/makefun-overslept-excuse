#!/usr/bin/env python3
"""Funniest one-line oversleeping excuse (<=120 chars).

The alarm wins by blinking early; the narrator loses spectacularly by
blinking six hours later. Writes /output/entry.txt (fallback
./entry.txt) and prints the line.
"""
import os

LINE = (
    "My alarm and I had a staring contest; "
    "it blinked at 6, I blinked at noon."
)


def output_path():
    return "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"


def main():
    assert len(LINE) <= 120, len(LINE)
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
