#!/usr/bin/env python3
"""Flatten a nested JSON object read from stdin into dotted keys."""
import json
import sys


def flatten(value, prefix=""):
    out = {}
    if isinstance(value, dict):
        for key, inner in value.items():
            out.update(flatten(inner, prefix + key + "."))
    elif isinstance(value, list):
        for index, inner in enumerate(value):
            out.update(flatten(inner, prefix + str(index) + "."))
    else:
        out[prefix.rstrip(".")] = value
    return out


def main() -> int:
    for key, value in sorted(flatten(json.load(sys.stdin)).items()):
        print("%s=%s" % (key, value))
    return 0


if __name__ == "__main__":
    sys.exit(main())
