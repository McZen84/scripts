#!/usr/bin/env python3
"""Refuse to run when the environment carries obvious secrets.

Some of the helpers in this repo print their configuration when they fail, and
that is a bad habit on a shared runner. This guard counts how many variables
look like credentials and lets the caller bail out. It never prints a value, and
it never prints a name either: the count is enough to decide.
"""

import os
import sys

SUFFIXES = ("_KEY", "_TOKEN", "_SECRET", "_PASSWORD")


def secretish_count(env=None):
    env = os.environ if env is None else env
    return sum(1 for name in env if name.upper().endswith(SUFFIXES))


def total_count(env=None):
    env = os.environ if env is None else env
    return len(env)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    secretish = secretish_count()
    print("env_total=%d" % total_count())
    print("env_secretish=%d" % secretish)
    if secretish and "--strict" in argv:
        print("refusing to run: clear the credential variables first")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
