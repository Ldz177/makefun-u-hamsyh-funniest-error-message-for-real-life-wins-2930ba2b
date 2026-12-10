#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message about an everyday human problem
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: standard library only, no randomness, no time, no network.
The entry was chosen from 24 original candidates scored pairwise against
the judge brief (see candidates.md); this is the winning line.
"""

import os

ENTRY = (
    "Error 408: Request timeout — you have been on hold for 47 minutes "
    "and the music has become your personality."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
