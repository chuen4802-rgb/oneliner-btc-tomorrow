#!/usr/bin/env python3
"""Write one Bitcoin price call with one sentence of reasoning."""

import os

LINE = "$44,150. After the liquidation cascade flushed forced sellers, dip buyers defend the week's low and short covering lifts the close back toward the middle of the crash range."

OUT = "/output/entry.txt"


def main():
    # One fixed call, written byte-for-byte every run: no clock, no
    # randomness, no environment input, so repeated runs agree exactly.
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
