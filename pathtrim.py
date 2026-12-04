#!/usr/bin/env python3
"""Shorten long filesystem paths for display, keeping the ends readable."""

import os
import sys


def trim(path: str, width: int = 48) -> str:
    """Return path shortened to width, with an ellipsis in the middle."""
    path = os.path.normpath(path)
    if len(path) <= width:
        return path
    keep = (width - 3) // 2
    return f"{path[:keep]}...{path[-keep:]}"


if __name__ == "__main__":
    width = int(sys.argv[1]) if len(sys.argv) > 1 else 48
    for line in sys.stdin:
        print(trim(line.strip(), width))
