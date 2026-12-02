#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after a week
without water to /output/entry.txt.

Bare stdlib Python, deterministic: the same line on every run. The line is
validated before it is written: UTF-8, 1-140 characters, one line, at most
20 words.
"""

import os
import sys

ENTRY = (
    "Day seven. The soil filed a missing-person report "
    "and named you as the suspect."
)

MAX_CHARS = 140
MAX_WORDS = 20


def validate(line):
    """Check the line against the bounty gate; return a list of problems."""
    problems = []
    if not line or not line.strip():
        problems.append("empty line")
    if len(line) > MAX_CHARS:
        problems.append("too long: %d chars (max %d)" % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        problems.append("not a single line")
    words = line.split()
    if len(words) > MAX_WORDS:
        problems.append("too many words: %d (max %d)" % (len(words), MAX_WORDS))
    return problems


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
