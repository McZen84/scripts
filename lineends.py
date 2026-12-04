#!/usr/bin/env python3
"""Report the line ending style used by a text file."""
import sys


def classify(data: bytes) -> str:
    crlf = data.count(b"\r\n")
    lf = data.count(b"\n") - crlf
    cr = data.count(b"\r") - crlf
    if crlf and not lf and not cr:
        return "crlf"
    if lf and not crlf and not cr:
        return "lf"
    if cr and not crlf and not lf:
        return "cr"
    if not (crlf or lf or cr):
        return "none"
    return "mixed"


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: lineends.py FILE [FILE ...]", file=sys.stderr)
        return 2
    for path in sys.argv[1:]:
        with open(path, "rb") as fh:
            data = fh.read()
        print("%s\t%s" % (path, classify(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
