#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late — make.fun bounty entry.

Writes a single line (1-200 characters): one deadpan excuse for being
late, to /output/entry.txt where the make.fun program/v1 harness reads
it. Set ENTRY_OUTPUT to write elsewhere when testing locally.

The excuse is specific and absurd rather than generic: a goldfish that
fakes its death, again, and a narrator who stayed for the sequel. One
joke, understood in two seconds, delivered without winking. "Again"
does the heavy lifting: it implies a history nobody asked about, and
"the sequel" treats a pet's fake death as a film franchise.
"""

import os
import sys

LINE = (
    "Sorry I'm late. My goldfish faked its death again, "
    "and I stayed for the sequel."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the bounty gate: one line of 1 to 200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS} to {MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> int:
    validate(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
