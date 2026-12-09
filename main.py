#!/usr/bin/env python3
"""Write the one-line commit message to /output/entry.txt.

Stdlib only, no network at runtime, deterministic: the same line every run.
"""

import os

ENTRY = "refactor: rename `x` to `y`, 214 files, 0 apologies"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
