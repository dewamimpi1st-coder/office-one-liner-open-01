#!/usr/bin/env python3
"""Office One-Liner Open entry.

Writes one short joke about office life to /output/entry.txt.

The joke is built from two clauses: a setup that earns its
punchline, and a punchline that turns a small win hollow.
The program takes no input, reads no files and uses no network,
so every run writes byte-identical output.
"""

from __future__ import annotations

import argparse
import os
import sys

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"

SETUP = "I got the last parking spot at 8:59 and spent all morning feeling like a winner"
PUNCH = "until I remembered I still had to go inside"


def build_line() -> str:
    """Join the setup and the punch into the single entry line."""
    first = SETUP.strip()
    second = PUNCH.strip()
    return f"{first}, {second}."


def validate(text: str) -> None:
    """Refuse any text the gate would refuse, before writing it."""
    if not text.strip():
        raise ValueError("entry is empty or only white space")
    length = len(text)
    if length < MIN_CHARS or length > MAX_CHARS:
        raise ValueError(
            f"entry is {length} characters, gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")


def parse_args(argv: list[str]) -> argparse.Namespace:
    """Read the output path; the default is the grader's path."""
    parser = argparse.ArgumentParser(
        description="Write the office one-liner to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help="path of the file to write (default: %(default)s)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Build the line, check it against the gate, write it out."""
    args = parse_args(sys.argv[1:] if argv is None else argv)
    line = build_line()
    validate(line)
    directory = os.path.dirname(args.output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(args.output, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
