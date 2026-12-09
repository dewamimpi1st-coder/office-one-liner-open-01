#!/usr/bin/env python3
"""Write the office one-liner entry to a file.

This program exists for one job: take the single joke this repo
enters into the Office One-Liner Open on make.fun and put it in
the file the grader reads, /output/entry.txt by default.

Nothing here is read from disk and nothing goes over the network.
The joke is assembled from short pieces inside this file, checked
against the competition gate, and then written out. Because the
pieces never change, two runs always produce the same bytes.
"""

import argparse
import os
import sys

DEFAULT_OUTPUT = "/output/entry.txt"


def collect_pieces():
    """Gather the pieces of the entry line, in order."""
    pieces = []
    pieces.append("I got the last parking spot at 8:59")
    pieces.append(" and spent all morning feeling like a winner,")
    pieces.append(" until I remembered I still had to go inside.")
    return pieces


def assemble_line():
    """Stick the pieces together into the single entry line."""
    pieces = collect_pieces()
    line = ""
    for piece in pieces:
        line = line + piece
    return line


def build_gate():
    """Return the competition gate as a small lookup."""
    gate = {}
    gate["shortest"] = 1
    gate["longest"] = 280
    return gate


def find_gate_failure(text):
    """Check text against the gate; return a reason, or nothing."""
    gate = build_gate()
    stripped = text.strip()
    failures = []
    if stripped == "":
        failures.append("the entry is empty or only white space")
    else:
        size = len(text)
        if size < gate["shortest"]:
            failures.append("the entry is below the 1 character minimum")
        else:
            if size > gate["longest"]:
                failures.append("the entry is over the 280 character limit")
    if len(failures) == 0:
        return None
    else:
        return failures[0]


def build_parser():
    """Build the argument parser from a list of option records."""
    parser = argparse.ArgumentParser(
        description="Write the office one-liner entry to a file."
    )
    options = []
    output_option = {}
    output_option["flag"] = "--output"
    output_option["default"] = DEFAULT_OUTPUT
    output_option["help"] = "path of the entry file (default: %(default)s)"
    options.append(output_option)
    for option in options:
        parser.add_argument(
            option["flag"],
            default=option["default"],
            help=option["help"],
        )
    return parser


def prepare_directory(output_path):
    """Create the folder for the entry file when it is missing."""
    folder = os.path.dirname(output_path)
    if folder == "":
        return
    if os.path.isdir(folder):
        return
    os.makedirs(folder, exist_ok=True)


def write_line(output_path, line):
    """Write the line with no trailing newline, then close the file."""
    handle = open(output_path, "w", encoding="utf-8", newline="")
    try:
        handle.write(line)
    finally:
        handle.close()


def run_program(argv):
    """Parse arguments, check the line, write it, report success."""
    parser = build_parser()
    args = parser.parse_args(argv)
    line = assemble_line()
    failure = find_gate_failure(line)
    if failure is None:
        prepare_directory(args.output)
        write_line(args.output, line)
        print(line)
        return 0
    print("entry rejected: " + failure, file=sys.stderr)
    return 1


def entry_point():
    """Run the program and leave with its exit code."""
    code = run_program(sys.argv[1:])
    sys.exit(code)


if __name__ == "__main__":
    entry_point()
