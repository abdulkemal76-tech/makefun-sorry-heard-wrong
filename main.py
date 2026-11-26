#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — make.fun entry.

Writes the single best one-line smart-speaker apology to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "Sorry, I heard 'wake me at seven' as 'wake me at Kevin', "
    "so Kevin has been standing by your bed since six."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
