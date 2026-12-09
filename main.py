#!/usr/bin/env python3
"""Write the one-line commit message to /output/entry.txt.

Stdlib only, no network at runtime, deterministic: the same line every run.
"""

import os

ENTRY = "refactor: rename `x` to `y`, 214 files, 0 apologies"


def main():
    # Gate self-check: the sealed scorer rejects anything outside 1-140
    # chars or spanning more than one line, so fail loudly here instead.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
