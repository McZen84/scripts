"""Read the host's name resolution and proxy settings.

The scripts in this collection run both on a laptop and on CI runners, and the
two disagree often enough that it is worth having one place that reports what
the current host is actually configured to do.
"""

import os
from urllib.parse import urlsplit

RESOLV = "/etc/resolv.conf"


def search_domains(path=RESOLV):
    """Return the search domains configured for this host."""
    out = []
    try:
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                parts = line.split()
                if parts and parts[0] in ("search", "domain"):
                    out.extend(parts[1:])
    except OSError:
        pass
    return out


def nameservers(path=RESOLV):
    """Return the nameservers configured for this host."""
    out = []
    try:
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                parts = line.split()
                if len(parts) > 1 and parts[0] == "nameserver":
                    out.append(parts[1])
    except OSError:
        pass
    return out


def proxy(env=None):
    """Return scheme, host and port of the HTTP proxy, or None when direct."""
    env = os.environ if env is None else env
    value = env.get("http_proxy") or env.get("HTTP_PROXY")
    if not value:
        return None
    parts = urlsplit(value if "//" in value else "//" + value)
    return {
        "scheme": parts.scheme or "http",
        "host": parts.hostname,
        "port": parts.port or 80,
        "userinfo": bool(parts.username),
    }


def summary():
    """Return a one-line, printable summary of this host's setup."""
    p = proxy()
    where = "direct" if p is None else f"{p['scheme']}://{p['host']}:{p['port']}"
    return (
        f"proxy={where} userinfo={'yes' if p and p['userinfo'] else 'no'} "
        f"nameservers={','.join(nameservers()) or 'none'} "
        f"search={','.join(search_domains()) or 'none'}"
    )


if __name__ == "__main__":
    print(summary())
