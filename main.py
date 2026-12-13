#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one Yelp-style review line to /output/entry.txt.

The reviewer is a 300-year-old elf archer. Her complaint is not the
usual respawn loop or loot hoard: her player treats the inventory
screen as a fashion show, spins her around choosing a hat, and then
sends her into battle barefoot for the look of it. The one-star
rating up front does the Yelp work before the joke lands.
"""

import os

LINE = (
    "★☆☆☆☆ I'm a 300-year-old elf archer, not a dress-up doll: "
    "he spun me in the inventory for 20 minutes picking a hat, "
    "then sent me into battle barefoot because boots 'ruined the vibe.'"
)

MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, gate allows 1-{MAX_CHARS}")
    if not LINE.strip():
        raise ValueError("line must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
