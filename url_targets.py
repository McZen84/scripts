#!/usr/bin/env python3
"""Load and normalise a list of target URLs from a plain text file.

Most of the scripts here take targets on the command line and each one parses
them a little differently. This helper keeps that in one place: read a file of
one target per line, skip blanks and comments, add a scheme when it is missing
and drop duplicates while keeping the original order.
"""

from urllib.parse import urlsplit, urlunsplit

DEFAULT_SCHEME = "http"


def normalise(target, default_scheme=DEFAULT_SCHEME):
    """Return a tidy absolute URL for one target, or None if it is unusable."""
    target = target.strip()
    if not target:
        return None
    if "://" not in target:
        target = "%s://%s" % (default_scheme, target)
    parts = urlsplit(target)
    if not parts.netloc:
        return None
    host = parts.netloc.lower()
    path = parts.path or "/"
    return urlunsplit((parts.scheme.lower(), host, path, parts.query, ""))


def load(path, default_scheme=DEFAULT_SCHEME):
    """Read targets from a file, one per line. '#' starts a comment."""
    seen = set()
    targets = []
    with open(path) as handle:
        for line in handle:
            line = line.split("#", 1)[0]
            url = normalise(line, default_scheme)
            if url and url not in seen:
                seen.add(url)
                targets.append(url)
    return targets


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("usage: url_targets.py <targets.txt>")
        sys.exit(1)
    for url in load(sys.argv[1]):
        print(url)
