"""Check that a list of URLs answers, with retries.

Written with `requests` rather than `urllib` because the retry and timeout
handling is a lot less code that way. Adds the first third party dependency to
this collection, see requirements.txt.
"""

import sys

import requests

TIMEOUT = 5


def check(url, attempts=2, timeout=TIMEOUT):
    """Return the status code for a URL, or None when it never answered."""
    for _ in range(attempts):
        try:
            return requests.get(url, timeout=timeout).status_code
        except requests.RequestException:
            continue
    return None


def main(argv):
    if len(argv) < 2:
        print("usage: httpcheck.py URL [URL ...]")
        return 2
    bad = 0
    for url in argv[1:]:
        status = check(url)
        print(f"{url} {status if status is not None else 'no answer'}")
        if status is None or status >= 400:
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
