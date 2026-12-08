#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry."""

ENTRY = "Two stars. He watered me twice in November, apologized out loud both times, then left for a week and closed the curtains on his way out."
# One review, one voice: the plant keeps score so the human cannot argue with it.


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
