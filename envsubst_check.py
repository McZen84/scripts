#!/usr/bin/env python3
"""List the ${NAME} placeholders in a template that the environment does not define."""
import os
import re
import sys

PLACEHOLDER = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}")


def missing(text: str):
    names = sorted(set(PLACEHOLDER.findall(text)))
    return [name for name in names if name not in os.environ]


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: envsubst_check.py TEMPLATE", file=sys.stderr)
        return 2
    with open(sys.argv[1], "r", encoding="utf-8") as fh:
        names = missing(fh.read())
    for name in names:
        print(name)
    return 1 if names else 0


if __name__ == "__main__":
    sys.exit(main())
