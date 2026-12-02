#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes a single line, spoken by the alarm clock itself, to /output/entry.txt:
the funniest excuse it can give for failing to wake its owner.
Deterministic, stdlib only, no network, no input files.
"""

import os

ENTRY = "I hit snooze on myself. Even alarm clocks need five more minutes."

# The kit's gate: /output/entry.txt must be UTF-8 text of 1 to 100
# characters, not only white space, and a single line.
MAX_CHARS = 100


def validate_entry(text: str) -> str:
    """Self-check the entry against the kit gate before writing it."""
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-100 characters"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    return text


def main() -> None:
    text = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
