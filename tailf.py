#!/usr/bin/env python3
"""Print the last N lines of a file without reading the whole file."""
import sys


def tail(path: str, count: int, block: int = 4096):
    with open(path, "rb") as fh:
        fh.seek(0, 2)
        size = fh.tell()
        data = b""
        while size > 0 and data.count(b"\n") <= count:
            step = min(block, size)
            size -= step
            fh.seek(size)
            data = fh.read(step) + data
    lines = data.splitlines()[-count:]
    return [line.decode("utf-8", "replace") for line in lines]


def main() -> int:
    if len(sys.argv) not in (2, 3):
        print("usage: tailf.py FILE [LINES]", file=sys.stderr)
        return 2
    count = int(sys.argv[2]) if len(sys.argv) == 3 else 10
    for line in tail(sys.argv[1], count):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
