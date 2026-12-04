#!/usr/bin/env python3
"""Wait until a TCP port accepts connections, with a timeout."""

import socket
import sys
import time


def wait(host: str, port: int, timeout: float = 30.0, step: float = 0.5) -> bool:
    """Return True once host:port accepts a connection, False on timeout."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            with socket.create_connection((host, port), timeout=step):
                return True
        except OSError:
            time.sleep(step)
    return False


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("usage: waitport.py HOST PORT [TIMEOUT]", file=sys.stderr)
        raise SystemExit(2)
    secs = float(sys.argv[3]) if len(sys.argv) > 3 else 30.0
    raise SystemExit(0 if wait(sys.argv[1], int(sys.argv[2]), secs) else 1)
