"""Resolve HTTP proxy settings from the environment.

Small helper so scripts in this collection behave the same on a laptop and in
CI, where outbound traffic usually has to go through a proxy.
"""

import os
from urllib.parse import urlsplit

PROXY_VARS = ("http_proxy", "HTTP_PROXY", "https_proxy", "HTTPS_PROXY")
BYPASS_VARS = ("no_proxy", "NO_PROXY")


def proxy_for(scheme="http", env=None):
    """Return the proxy URL for a scheme, or None when direct access is used."""
    env = os.environ if env is None else env
    for name in PROXY_VARS:
        if name.lower().startswith(scheme.lower()):
            value = env.get(name)
            if value:
                return value
    return None


def bypass_list(env=None):
    """Return the hosts that must not go through the proxy."""
    env = os.environ if env is None else env
    for name in BYPASS_VARS:
        value = env.get(name)
        if value:
            return [h.strip() for h in value.split(",") if h.strip()]
    return []


def describe(env=None):
    """Return a short, printable summary of the proxy configuration."""
    env = os.environ if env is None else env
    lines = []
    for scheme in ("http", "https"):
        url = proxy_for(scheme, env)
        if url is None:
            lines.append(f"{scheme}: direct")
            continue
        parts = urlsplit(url)
        host = parts.hostname or "?"
        port = parts.port or ("443" if parts.scheme == "https" else "80")
        lines.append(f"{scheme}: {host}:{port}")
    bypass = bypass_list(env)
    lines.append("bypass: " + (", ".join(bypass) if bypass else "none"))
    return "\n".join(lines)


if __name__ == "__main__":
    print(describe())
