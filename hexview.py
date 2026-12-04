#!/usr/bin/env python3
"""Print a compact hex and ASCII view of a file, for eyeballing binary blobs."""

import sys


def rows(data: bytes, width: int = 16):
    """Yield (offset, hex, ascii) rows for the given bytes."""
    for off in range(0, len(data), width):
        chunk = data[off:off + width]
        hexed = " ".join(f"{b:02x}" for b in chunk)
        text = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        yield off, hexed.ljust(width * 3 - 1), text


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: hexview.py FILE", file=sys.stderr)
        return 2
    with open(sys.argv[1], "rb") as fh:
        data = fh.read()
    for off, hexed, text in rows(data):
        print(f"{off:08x}  {hexed}  {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
