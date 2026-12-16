#!/usr/bin/env python3
"""One-line bathroom-mirror note for the make.fun bounty.

The note is written to /output/entry.txt when that directory is
available (the program/v1 harness), and printed to stdout either way.
"""

import os

NOTE = (
    "Note to self, for the boss: sorry it's late — I fixed one bug "
    "at 11pm, broke two working things, and stayed up undoing my own help."
)


def main() -> None:
    output_dir = "/output"
    if os.path.isdir(output_dir):
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
