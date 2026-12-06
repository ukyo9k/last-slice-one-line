#!/usr/bin/env python3
"""Last Slice, One Line — make.fun bounty entry.

Writes one original funny line, spoken by the last slice of pizza left
in the box that nobody took, to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output).
"""

import os

ENTRY = "The lid closed at midnight, the fridge light stayed on, and I'm the only slice who knows \u2014 and now you'll never know either."


def main() -> None:
    line = ENTRY
    if not (1 <= len(line) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
