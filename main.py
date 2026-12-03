#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one line - the funniest possible excuse for being late to work -
to /output/entry.txt. The line is fixed and deterministic.
"""

import os

ENTRY = "Sorry I'm late \u2014 my smart lock updated overnight and now it only opens if I sing it a song."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")

if __name__ == "__main__":
    main()
