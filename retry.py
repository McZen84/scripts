#!/usr/bin/env python3
"""A tiny retry helper with exponential backoff.

Used by the small fetch scripts in this repo so a single flaky network call does
not fail a whole run.
"""

import time


def retry(func, attempts=4, base=0.5, factor=2.0, exceptions=(OSError,)):
    """Call func() until it returns without raising, or attempts run out."""
    delay = base
    last = None
    for attempt in range(1, attempts + 1):
        try:
            return func()
        except exceptions as exc:
            last = exc
            if attempt == attempts:
                break
            time.sleep(delay)
            delay *= factor
    raise last


def main():
    state = {"n": 0}

    def flaky():
        state["n"] += 1
        if state["n"] < 3:
            raise OSError("not yet")
        return "ok after %d attempts" % state["n"]

    print(retry(flaky, base=0.01))


if __name__ == "__main__":
    main()
