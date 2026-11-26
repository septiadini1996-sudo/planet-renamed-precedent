#!/usr/bin/env python3
"""Rename the Planet — a one-line entry for the make.fun bounty.

Writes a single line to /output/entry.txt: a formal naming-circular
line that renames Venus and says why, in the same breath.
Deterministic, no network, no input.
"""

import os

ENTRY = (
    "IAU Circular 2214 \u2014 Venus is hereby renamed PRECEDENT: first world "
    "to cook itself in its own atmosphere, judgment final, entered into "
    "the record as a warning to the third planet."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
