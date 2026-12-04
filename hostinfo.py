#!/usr/bin/env python3
"""Print a short summary of the local host."""

import argparse
import platform
import socket


def summary(fqdn=False):
    name = socket.getfqdn() if fqdn else socket.gethostname()
    return {
        "host": name,
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
    }


def main():
    ap = argparse.ArgumentParser(description="Print a short host summary.")
    ap.add_argument("--fqdn", action="store_true", help="use the fully qualified name")
    args = ap.parse_args()
    for key, value in summary(args.fqdn).items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
