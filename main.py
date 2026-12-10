#!/usr/bin/env python3
"""Writes the funniest one-line excuse for being late to /output/entry.txt.

Stdlib only. Exactly one line, 1-120 characters, UTF-8.
"""

import os

EXCUSE = (
    "I was ready on time, but the cat sat on my laptop and, "
    "legally, I couldn't move until she did."
)


def main() -> None:
    text = EXCUSE.strip()
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
