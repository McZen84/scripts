"""Resolve hostnames with a small on-disk cache.

The cache lives in the system temp directory, so repeated runs inside one
shell session do not hit DNS again. Entries older than TTL are refreshed.
"""

import json
import os
import socket
import tempfile
import time

CACHE_PATH = os.path.join(tempfile.gettempdir(), "hostcache.json")
TTL_SECONDS = 3600


def _load():
    try:
        with open(CACHE_PATH, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return {"built": 0.0, "hosts": {}}
    if not isinstance(data, dict):
        return {"built": 0.0, "hosts": {}}
    data.setdefault("built", 0.0)
    data.setdefault("hosts", {})
    return data


def _save(data):
    with open(CACHE_PATH, "w", encoding="utf-8") as handle:
        json.dump(data, handle)


def resolve(name):
    """Return the IPv4 address for name, using the cache when it is fresh."""
    data = _load()
    fresh = time.time() - data["built"] < TTL_SECONDS
    if fresh and name in data["hosts"]:
        return data["hosts"][name]
    address = socket.gethostbyname(name)
    if not fresh:
        data = {"built": time.time(), "hosts": {}}
    data["hosts"][name] = address
    _save(data)
    return address


if __name__ == "__main__":
    import sys

    for host in sys.argv[1:]:
        print(host, resolve(host))
