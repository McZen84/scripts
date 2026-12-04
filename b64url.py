#!/usr/bin/env python3
"""Base64url helpers for working with JWT segments and similar values."""

import base64
import sys


def decode(value: str) -> bytes:
    """Decode a base64url string, adding the padding that is often stripped."""
    pad = "=" * (-len(value) % 4)
    return base64.urlsafe_b64decode(value + pad)


def encode(data: bytes) -> str:
    """Encode bytes as base64url without padding."""
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("-d", "-e"):
        print("usage: b64url.py -d|-e VALUE", file=sys.stderr)
        raise SystemExit(2)
    if sys.argv[1] == "-d":
        sys.stdout.buffer.write(decode(sys.argv[2]))
    else:
        print(encode(sys.argv[2].encode()))
