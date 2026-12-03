#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one line - the funniest possible excuse for being late to work -
to /output/entry.txt. The line is fixed and deterministic.
"""

import os

ENTRY = "Sorry I'm late \u2014 my smart lock updated overnight and now it only opens if I sing it a song."

# Competition gate (RULES.txt): one line, under 160 characters.
MAX_CHARS = 160


def validate(entry: str) -> str:
    line = entry.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) >= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is under {MAX_CHARS}")
    if not line:
        raise ValueError("entry must not be empty")
    return line


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    print(f"({len(entry)} characters)")

if __name__ == "__main__":
    main()
