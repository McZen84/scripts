#!/usr/bin/env python3
"""Convert an HTTP date header value to an ISO 8601 timestamp."""
import sys
from email.utils import parsedate_to_datetime


def convert(value: str) -> str:
    return parsedate_to_datetime(value).isoformat()


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: httpdates.py 'Wed, 21 Oct 2015 07:28:00 GMT'", file=sys.stderr)
        return 2
    try:
        print(convert(sys.argv[1]))
    except (TypeError, ValueError) as exc:
        print("could not parse: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
