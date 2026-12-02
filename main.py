#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes a single line, spoken by the alarm clock itself, to /output/entry.txt:
the funniest excuse it can give for failing to wake its owner.
Deterministic, stdlib only, no network, no input files.
"""

import os

ENTRY = "I hit snooze on myself. Even alarm clocks need five more minutes."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
