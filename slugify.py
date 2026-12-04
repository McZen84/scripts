#!/usr/bin/env python3
"""Turn a title into a filename safe slug."""
import re
import sys

_CLEAN = re.compile(r"[^a-z0-9]+")


def slugify(title: str, maxlen: int = 60) -> str:
    slug = _CLEAN.sub("-", title.strip().lower()).strip("-")
    if len(slug) > maxlen:
        slug = slug[:maxlen].rstrip("-")
    return slug or "untitled"


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: slugify.py TITLE", file=sys.stderr)
        return 2
    print(slugify(" ".join(sys.argv[1:])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
