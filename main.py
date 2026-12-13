#!/usr/bin/env python3
"""Barefoot for the Vibe.

A 300-year-old elf archer leaves a one-star Yelp review of her player,
who spent twenty minutes dressing her up in the inventory and then sent
her into battle without boots. The program writes that single review
line to /output/entry.txt exactly as written below, with no trailing
newline, so the grader reads one clean line and nothing else.
"""

import os
import sys

# The entry itself: a star rating, then the complaint. Keep it under
# 200 characters so it stays a one-line review, not a memoir.
LINE = (
    "★☆☆☆☆ I'm a 300-year-old elf archer, not a dress-up doll: "
    "he spun me in the inventory for 20 minutes picking a hat, "
    "then sent me into battle barefoot because boots 'ruined the vibe.'"
)

OUTPUT_PATH = "/output/entry.txt"


STAR_GLYPHS = "★☆"


def validate(line):
    """Reject anything that is not a plausible one-line review."""
    if not 1 <= len(line) <= 199:
        raise ValueError(
            "review must be 1-199 characters, got %d" % len(line)
        )
    # One line means one line: no embedded breaks, no stray padding
    # that a grader might count or strip differently.
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if line != line.strip():
        raise ValueError("review must not start or end with whitespace")
    # A Yelp review opens with its rating: exactly five star glyphs,
    # filled or empty, then a space before the words start.
    rating, sep, rest = line.partition(" ")
    if (
        len(rating) != 5
        or any(glyph not in STAR_GLYPHS for glyph in rating)
        or not sep
        or not rest
    ):
        raise ValueError("review must open with a five-star rating")
    return line


def main():
    line = validate(LINE)
    # The output directory may not exist yet in a fresh runtime.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the line verbatim: UTF-8 for the stars, no trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # Round-trip check: read the file back as raw bytes and confirm it
    # holds exactly the line, byte for byte, with nothing appended.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != line.encode("utf-8"):
        raise RuntimeError(
            "output mismatch: %d bytes on disk, expected %d"
            % (len(written), len(line.encode("utf-8")))
        )
    print("wrote %d chars to %s" % (len(line), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
