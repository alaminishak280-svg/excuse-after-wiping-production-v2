#!/usr/bin/env python3
# One-line excuse entry for make.fun — writes the excuse to /output/entry.txt
"""One-line make.fun entry: The Excuse You Blurt Out After Wiping Production.

Writes exactly one sentence — the excuse a developer blurts out the instant
the production database is gone — to the output file. Standard library only,
no network, no model calls, fully deterministic: every run produces the same
101 bytes.
"""

import os

LINE = "In my defense, I was only testing our disaster recovery plan, and the plan was a PDF named hope.pdf."


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
