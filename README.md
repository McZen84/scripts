# scripts

A small collection of single purpose command line helpers. Nothing here needs a
build step: each file runs on its own.

## Helpers

| file | what it does |
|------|--------------|
| `httpcheck.py` | checks that a list of URLs answers, with one retry |
| `proxyenv.py` | reports the HTTP proxy settings of the current host |

## Running them

```
python3 httpcheck.py https://example.com https://example.org
```

Exit status is `0` when every URL answered below 400, `1` otherwise, and `2` for
a usage error.

## Notes on environments

`httpcheck.py` uses `requests`, which picks up `http_proxy`, `https_proxy` and
`no_proxy` from the environment. On a runner that has a proxy configured, a
failed check can therefore mean either that the target is down or that the proxy
would not serve the request, and the two look the same in the output. This
section should say how to tell them apart, once that is settled.
