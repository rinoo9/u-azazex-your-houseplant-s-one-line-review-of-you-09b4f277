#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the one-line houseplant review to /output/entry.txt.
Pure standard library, deterministic: the same text on every run.
"""

import os

ENTRY = "Five stars for sunlight, zero for consistency. He waters me when he remembers I exist, which is whenever I start dying dramatically."
# The review is a single line: no trailing newline, so the entry stays
# within the 1-199 character gate exactly as written.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
