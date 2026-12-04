#!/usr/bin/env python3
"""Convert a TSV file with a header row into a list of JSON objects."""

import csv
import json
import sys


def convert(fh):
    """Return the rows of a TSV stream as dictionaries keyed by the header."""
    return list(csv.DictReader(fh, delimiter="\t"))


if __name__ == "__main__":
    src = open(sys.argv[1], newline="") if len(sys.argv) > 1 else sys.stdin
    with src:
        json.dump(convert(src), sys.stdout, indent=2)
        sys.stdout.write("\n")
