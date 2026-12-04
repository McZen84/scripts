#!/usr/bin/env python3
"""Parse simple KEY=VALUE configuration lines into a dictionary."""

import sys


def parse(lines):
    """Return a dict from KEY=VALUE lines, ignoring blanks and # comments."""
    out = {}
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        out[key.strip()] = value.strip().strip('"').strip("'")
    return out


if __name__ == "__main__":
    src = open(sys.argv[1]) if len(sys.argv) > 1 else sys.stdin
    with src:
        for key, value in parse(src).items():
            print(f"{key}\t{value}")
