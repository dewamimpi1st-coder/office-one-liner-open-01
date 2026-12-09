#!/usr/bin/env python3
"""Office one-liner entry for make.fun.

Writes a single short joke about office life to a text file and to
standard output. The program needs no input, reads no other files, and
makes no network calls, so every run produces exactly the same bytes.

The joke is checked before anything is written: it must be real text,
not empty and not only whitespace, and between 1 and 280 characters
long, which is the gate the competition applies to the entry file.
"""

import argparse
import sys
from pathlib import Path

JOKE = (
    "My out-of-office says I'm on holiday, but my laptop came too, "
    "so technically the holiday is just a meeting with a better view."
)

LOWER_BOUND = 1
UPPER_BOUND = 280

DEFAULT_OUTPUT = "/output/entry.txt"


def gate_problem(text):
    """Return a short description of why text fails the gate, or None."""
    if not text:
        return "the entry is empty"
    if text.strip() == "":
        return "the entry is only whitespace"
    size = len(text)
    if size < LOWER_BOUND:
        return "the entry is shorter than %d character" % LOWER_BOUND
    if size > UPPER_BOUND:
        return "the entry is %d characters, over the %d limit" % (
            size,
            UPPER_BOUND,
        )
    return None


def parse_arguments(argv):
    parser = argparse.ArgumentParser(
        description="Write the office one-liner entry to a file."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help="path of the entry file (default: %(default)s)",
    )
    return parser.parse_args(argv)


def run(argv):
    args = parse_arguments(argv)
    problem = gate_problem(JOKE)
    if problem is not None:
        print("refusing to write entry: %s" % problem, file=sys.stderr)
        return 1
    destination = Path(args.output)
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(JOKE + "\n", encoding="utf-8")
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
