#!/usr/bin/env python3
"""Drop duplicate objects from a JSON array, keeping the first of each."""
import json
import sys


def dedupe(items):
    seen = set()
    out = []
    for item in items:
        key = json.dumps(item, sort_keys=True)
        if key in seen:
            continue
        seen.add(key)
        out.append(item)
    return out


def main() -> int:
    data = json.load(sys.stdin)
    if not isinstance(data, list):
        print("input must be a JSON array", file=sys.stderr)
        return 2
    json.dump(dedupe(data), sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
