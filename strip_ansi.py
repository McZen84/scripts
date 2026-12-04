#!/usr/bin/env python3
"""Strip ANSI escape sequences from text, for cleaning up captured output."""

import re
import sys

ANSI = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]")


def strip(text: str) -> str:
    """Return text without ANSI escape sequences."""
    return ANSI.sub("", text)


if __name__ == "__main__":
    src = open(sys.argv[1]) if len(sys.argv) > 1 else sys.stdin
    with src:
        for line in src:
            sys.stdout.write(strip(line))
