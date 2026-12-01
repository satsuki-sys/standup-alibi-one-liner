#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes a single-sentence excuse for missing the morning standup
to /output/entry.txt. Deterministic: the text is hardcoded.
"""

import os

ENTRY = (
    "Sorry I missed standup \u2014 my smart lock updated its firmware and "
    "locked me out of my own flat, so I attended from the pavement, waving "
    "at my laptop through the window."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
