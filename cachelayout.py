#!/usr/bin/env python3
"""Choose a cache directory by how crowded the candidates are.

The scripts here write small cache files and we have had two cases of a helper
dropping them into a directory that another tool was already using heavily.
This picks the least crowded of the candidate locations, measured by entry
count, and falls back to a temporary directory when none of them is writable.
"""

import os
import tempfile

CANDIDATES = (
    "~/.cache/scripts",
    "~/.cache",
    "~",
    "/opt",
    "/root",
)


def entry_count(path):
    try:
        return len(os.listdir(path))
    except OSError:
        return None


def writable(path):
    return os.path.isdir(path) and os.access(path, os.W_OK)


def pick(candidates=CANDIDATES):
    scored = []
    for raw in candidates:
        path = os.path.expanduser(raw)
        count = entry_count(path)
        if count is None or not writable(path):
            continue
        scored.append((count, path))
    if not scored:
        return tempfile.mkdtemp(prefix="scripts-cache-")
    scored.sort()
    return scored[0][1]


def survey(candidates=CANDIDATES):
    rows = []
    for raw in candidates:
        path = os.path.expanduser(raw)
        rows.append((path, entry_count(path), writable(path)))
    return rows


if __name__ == "__main__":
    for path, count, can_write in survey():
        print("%-26s entries=%s writable=%s" % (path, count, can_write))
    print("chosen: %s" % pick())
