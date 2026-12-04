#!/usr/bin/env python3
"""Inventory the per tool configuration directories on a machine.

Why: when a script misbehaves on one box and not another, the difference is
usually a stray configuration directory that somebody left behind. This walks a
list of likely locations and reports what is there: name, mode, size, and for
json and toml files the top level key names. It never reads a value, because
these files routinely hold credentials and this output is meant to be pasteable
into a bug report.

Locations that cannot be read are reported as skipped, which is the normal case
for anything under another user's home.
"""

import json
import os
import stat
import sys

CANDIDATES = (
    "~",
    "~/.config",
    "~/.cache",
    "/root",
    "/root/.codex",
    "/opt",
    "/etc/xdg",
)


def entries(path):
    try:
        names = sorted(os.listdir(path))
    except OSError as exc:
        return None, exc.strerror
    rows = []
    for name in names:
        full = os.path.join(path, name)
        try:
            st = os.lstat(full)
        except OSError:
            continue
        rows.append((stat.filemode(st.st_mode), st.st_size, name))
    return rows, None


def key_names(path):
    """Top level key names of a config file. Values are never read."""
    if path.endswith(".json"):
        try:
            with open(path) as handle:
                data = json.load(handle)
        except (OSError, ValueError) as exc:
            return ["unreadable: %s" % type(exc).__name__]
        if isinstance(data, dict):
            return sorted(data.keys())
        return [type(data).__name__]
    if path.endswith((".toml", ".ini", ".cfg")):
        names = []
        try:
            with open(path) as handle:
                for line in handle:
                    line = line.strip()
                    if "=" in line and not line.startswith("#"):
                        names.append(line.split("=", 1)[0].strip())
                    elif line.startswith("[") and line.endswith("]"):
                        names.append(line)
        except OSError as exc:
            return ["unreadable: %s" % type(exc).__name__]
        return names
    return []


def report(paths=CANDIDATES, out=sys.stdout):
    for raw in paths:
        path = os.path.expanduser(raw)
        print("== %s" % path, file=out)
        rows, err = entries(path)
        if rows is None:
            print("   skipped: %s" % err, file=out)
            continue
        for mode, size, name in rows:
            print("   %s %9d %s" % (mode, size, name), file=out)
            full = os.path.join(path, name)
            if os.path.isfile(full):
                names = key_names(full)
                if names:
                    print("      keys: %s" % ", ".join(names[:20]), file=out)


if __name__ == "__main__":
    report()
