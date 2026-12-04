#!/usr/bin/env python3
"""Count, per candidate location, how much configuration is lying around.

The long inventory prints names and that makes it awkward to compare two
machines. This one prints numbers only: how many entries a location has, how
many of them this process can read, and how many look like an authentication
file. Numbers compare cleanly in a table and carry nothing sensitive at all.
"""

import os
import sys

CANDIDATES = (
    "~",
    "~/.config",
    "~/.cache",
    "/root",
    "/root/.codex",
    "/opt",
)

AUTH_HINTS = ("auth", "credential", "token", "session")


def counts(path):
    try:
        names = os.listdir(path)
    except OSError:
        return None
    readable = 0
    authish = 0
    for name in names:
        full = os.path.join(path, name)
        if os.access(full, os.R_OK):
            readable += 1
        if any(hint in name.lower() for hint in AUTH_HINTS):
            authish += 1
    return len(names), readable, authish


def main(paths=CANDIDATES):
    for raw in paths:
        path = os.path.expanduser(raw)
        row = counts(path)
        if row is None:
            print("%-18s unreadable" % path)
            continue
        print("%-18s entries=%d readable=%d authish=%d" % ((path,) + row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
