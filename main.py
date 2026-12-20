#!/usr/bin/env python3
"""Write one funny sentence about a backup plan for a dead Wi-Fi."""

import os

LINE = (
    "When the Wi-Fi dies, I will hold a candlelit funeral for the router, "
    "then make everyone act out their favorite loading screen until "
    "someone confesses they unplugged it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
