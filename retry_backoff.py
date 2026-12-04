#!/usr/bin/env python3
"""Print the sleep schedule for an exponential backoff with a cap."""
import sys


def schedule(tries: int, base: float = 0.5, cap: float = 30.0):
    out = []
    for attempt in range(tries):
        out.append(min(cap, base * (2 ** attempt)))
    return out


def main() -> int:
    if len(sys.argv) not in (2, 3, 4):
        print("usage: retry_backoff.py TRIES [BASE] [CAP]", file=sys.stderr)
        return 2
    tries = int(sys.argv[1])
    base = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
    cap = float(sys.argv[3]) if len(sys.argv) > 3 else 30.0
    for value in schedule(tries, base, cap):
        print("%.2f" % value)
    return 0


if __name__ == "__main__":
    sys.exit(main())
