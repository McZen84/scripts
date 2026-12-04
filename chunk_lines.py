#!/usr/bin/env python3
"""Split stdin into files of at most N lines each."""
import sys


def main() -> int:
    if len(sys.argv) not in (2, 3):
        print("usage: chunk_lines.py LINES [PREFIX]", file=sys.stderr)
        return 2
    size = int(sys.argv[1])
    prefix = sys.argv[2] if len(sys.argv) == 3 else "chunk"
    index = 0
    buffer = []
    for line in sys.stdin:
        buffer.append(line)
        if len(buffer) == size:
            with open("%s_%03d.txt" % (prefix, index), "w", encoding="utf-8") as fh:
                fh.writelines(buffer)
            print("%s_%03d.txt" % (prefix, index))
            buffer = []
            index += 1
    if buffer:
        with open("%s_%03d.txt" % (prefix, index), "w", encoding="utf-8") as fh:
            fh.writelines(buffer)
        print("%s_%03d.txt" % (prefix, index))
    return 0


if __name__ == "__main__":
    sys.exit(main())
