#!/usr/bin/env python3
"""Print a short summary of the runtime environment.

Handy when a script behaves differently on a laptop, in a container and on a CI
runner: run this first and compare the two outputs side by side.
"""

import os
import platform
import shutil
import sys

INTERESTING = (
    "CI",
    "HOME",
    "PATH",
    "PWD",
    "SHELL",
    "TMPDIR",
    "VIRTUAL_ENV",
)


def platform_summary():
    return [
        ("python", sys.version.split()[0]),
        ("system", platform.system()),
        ("release", platform.release()),
        ("machine", platform.machine()),
    ]


def tool_summary(names=("git", "python3", "node", "curl")):
    rows = []
    for name in names:
        rows.append((name, shutil.which(name) or "not found"))
    return rows


def env_summary(keys=INTERESTING):
    rows = []
    for key in keys:
        value = os.environ.get(key)
        rows.append((key, value if value is not None else "unset"))
    return rows


def disk_summary(path="/"):
    total, used, free = shutil.disk_usage(path)
    gb = 1024 ** 3
    return [
        ("path", path),
        ("total_gb", "%.1f" % (total / gb)),
        ("free_gb", "%.1f" % (free / gb)),
    ]


def render(title, rows):
    print(title)
    for key, value in rows:
        print("  %-12s %s" % (key, value))


def main():
    render("platform:", platform_summary())
    render("tools:", tool_summary())
    render("environment:", env_summary())
    render("disk:", disk_summary())
    return 0


if __name__ == "__main__":
    sys.exit(main())
