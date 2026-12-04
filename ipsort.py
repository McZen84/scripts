#!/usr/bin/env python3
"""Sort a list of IPv4 addresses numerically, read from stdin or a file."""

import ipaddress
import sys


def sort_addresses(lines):
    """Return the valid IPv4 addresses from lines, sorted numerically."""
    addrs = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            addrs.append(ipaddress.IPv4Address(line))
        except ValueError:
            print(f"skipping {line!r}", file=sys.stderr)
    return sorted(addrs)


if __name__ == "__main__":
    src = open(sys.argv[1]) if len(sys.argv) > 1 else sys.stdin
    with src:
        for addr in sort_addresses(src):
            print(addr)
