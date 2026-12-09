#!/usr/bin/env python3
"""Write the one-line commit message to /output/entry.txt.

Stdlib only, no network at runtime, deterministic: the same line every run.
"""

import os

ENTRY = "refactor: rename `x` to `y`, 214 files, 0 apologies"


def check_entry(line):
    """Fail loudly if the line would be rejected by the sealed scorer."""
    assert 1 <= len(line) <= 140, "entry must be 1-140 chars"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be whitespace-only"
    return line


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Round-trip check: what landed on disk must be exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry did not round-trip"
    assert written.strip(), "entry must not be whitespace-only"


if __name__ == "__main__":
    main()
