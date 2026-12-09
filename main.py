#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes one original single-sentence joke about being lazy
to /output/entry.txt (1-140 characters, UTF-8).
Standard library only, fully deterministic, no network, no API keys.
"""

import os

LINE = (
    "I struck a deal with my bed: it never judges me for staying in it "
    "all day, and I never judge it for the crumbs."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 140 characters, not only whitespace.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry line must be 1-140 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
