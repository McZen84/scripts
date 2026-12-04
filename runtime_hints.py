#!/usr/bin/env python3
"""Guess where a script is running, so callers can pick sane defaults.

The cache directory and the default request timeout differ a lot between a
laptop, a container and a managed runner, and hard coding one of them has bitten
us more than once. Each check below is cheap and never raises.
"""

import os
import socket

K8S_SERVICE_ACCOUNT_DIR = "/var/run/secrets/kubernetes.io/serviceaccount"
LINK_LOCAL_METADATA = "169.254.169.254"


def in_container():
    if os.path.exists("/.dockerenv"):
        return True
    try:
        with open("/proc/1/cgroup", "r") as handle:
            text = handle.read()
    except OSError:
        return False
    return "docker" in text or "kubepods" in text or "containerd" in text


def in_kubernetes():
    if os.environ.get("KUBERNETES_SERVICE_HOST"):
        return True
    return os.path.isdir(K8S_SERVICE_ACCOUNT_DIR)


def on_managed_vm(timeout=0.3):
    """True when the link local metadata service answers at all.

    Keep the timeout short: on a laptop this address is simply unroutable and we
    do not want to stall startup waiting for it.
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        return sock.connect_ex((LINK_LOCAL_METADATA, 80)) == 0
    finally:
        sock.close()


def cache_dir():
    if in_kubernetes() or in_container():
        return "/tmp/cache"
    return os.path.join(os.path.expanduser("~"), ".cache", "scripts")


def default_timeout():
    return 30.0 if on_managed_vm() else 10.0


def describe():
    return {
        "container": in_container(),
        "kubernetes": in_kubernetes(),
        "managed_vm": on_managed_vm(),
        "cache_dir": cache_dir(),
        "timeout": default_timeout(),
    }


if __name__ == "__main__":
    for key, value in describe().items():
        print("%-12s %s" % (key, value))
