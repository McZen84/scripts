#!/usr/bin/env python3
"""Lowercase and underscore the keys of a JSON object read from stdin."""
import json
import re
import sys

_CLEAN = re.compile(r"[^a-z0-9]+")


def norm(key: str) -> str:
    return _CLEAN.sub("_", key.strip().lower()).strip("_")


def walk(value):
    if isinstance(value, dict):
        return {norm(k): walk(v) for k, v in value.items()}
    if isinstance(value, list):
        return [walk(v) for v in value]
    return value


def main() -> int:
    json.dump(walk(json.load(sys.stdin)), sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
