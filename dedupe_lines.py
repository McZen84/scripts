#!/usr/bin/env python3
"""Remove duplicate lines from a file while keeping the original order."""

import sys


def dedupe(lines):
    """Yield lines in order, skipping ones already seen."""
    seen = set()
    for line in lines:
        key = line.rstrip("\n")
        if key in seen:
            continue
        seen.add(key)
        yield line


if __name__ == "__main__":
    src = open(sys.argv[1]) if len(sys.argv) > 1 else sys.stdin
    with src:
        sys.stdout.writelines(dedupe(src))
