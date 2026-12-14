#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — writes the entry line to entry.txt."""

import os

LINE = (
    "Dad's bacon-pan toast: press thick bread into the still-sizzling bacon "
    "fat, one side only, so it comes up salty-crisp and smoky with a soft "
    "pale top — he called that side 'the handle.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
