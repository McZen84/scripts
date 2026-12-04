#!/usr/bin/env python3
"""Small helpers for reading local network interface details."""

import socket


def hostname():
    """Return the short hostname of this machine."""
    return socket.gethostname()


def local_ip():
    """Return the IP address used for outbound traffic, without sending data."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 1))
        return s.getsockname()[0]
    finally:
        s.close()


if __name__ == "__main__":
    print(hostname(), local_ip())
