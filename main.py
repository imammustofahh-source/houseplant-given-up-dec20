#!/usr/bin/env python3
"""Write the houseplant's quiet resignation to /output/entry.txt.

It gave up months ago; the plastic twin does the visible work now.
"""

import os

LINE = (
    "Tell Maya I stopped photosynthesizing in June; her plant-sitter Budi "
    "waters my plastic twin while I collect the sympathy compliments."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
