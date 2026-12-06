#!/usr/bin/env python3
"""Last Slice, One Line — entry for make.fun bounty
u-adzinsyariif-last-slice-one-line-12be72c5.

Writes exactly one line, in the voice of the last slice of pizza
left in the box that nobody took, to /output/entry.txt.
Deterministic, stdlib only, no network, no secrets.
"""

import os

LINE = (
    "They shut the lid, switched off the light, and left me here \u2014 "
    "the last slice, and the only witness to everything said over this box."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
