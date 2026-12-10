#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes exactly one line to <output>/entry.txt: the note a neglected
houseplant leaves for the person who forgot to water it.

Stdlib only, no network, fully deterministic.
"""

import argparse
import os
import sys

LINE = (
    "Dear Alex, it's your monstera \u2014 seventeen days since your last "
    "visit with the watering can, and my leaves have taken to bowing "
    "every time you walk past."
)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the houseplant's note to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
