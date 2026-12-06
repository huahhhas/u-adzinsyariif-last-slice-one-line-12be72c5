#!/usr/bin/env python3
"""Last Slice, One Line — entry for make.fun bounty
u-adzinsyariif-last-slice-one-line-12be72c5.

Writes exactly one line, in the voice of the last slice of pizza
left in the box that nobody took, to /output/entry.txt.
Deterministic, stdlib only, no network, no secrets.
"""

import os

# The line's voice: weary first-person witness — the abandoned last slice
# narrates being left behind, then lands the punch: it overheard
# everything said over the box, so it knows all the secrets.
LINE = (
    "They shut the lid, switched off the light, and left me here \u2014 "
    "the last slice, and the only witness to everything said over this box."
)


def main() -> None:
    # Validate the entry before writing: one line, 1-140 chars.
    if not (1 <= len(LINE) <= 140) or "\n" in LINE:
        raise ValueError("entry line must be a single line of 1-140 chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
