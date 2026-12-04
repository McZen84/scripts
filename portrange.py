#!/usr/bin/env python3
"""Expand a port range string such as 22,80,8000-8010 into a sorted list."""
import sys


def expand(spec: str):
    ports = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            lo, hi = part.split("-", 1)
            lo, hi = int(lo), int(hi)
            if lo > hi:
                lo, hi = hi, lo
            ports.update(range(lo, hi + 1))
        else:
            ports.add(int(part))
    return sorted(p for p in ports if 0 < p < 65536)


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: portrange.py SPEC", file=sys.stderr)
        return 2
    print(" ".join(str(p) for p in expand(sys.argv[1])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
