"""Report on the hostcache file written by hostcache.py."""

import json
import os
import tempfile
import time

CACHE_PATH = os.path.join(tempfile.gettempdir(), "hostcache.json")


def stats(path=CACHE_PATH):
    """Return (entry count, age in seconds) for the cache, or None if absent."""
    if not os.path.exists(path):
        return None
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return None
    hosts = data.get("hosts", {}) if isinstance(data, dict) else {}
    built = data.get("built", 0.0) if isinstance(data, dict) else 0.0
    return len(hosts), max(0.0, time.time() - float(built))


if __name__ == "__main__":
    result = stats()
    if result is None:
        print("no cache")
    else:
        print("entries %d, age %.0fs" % result)
