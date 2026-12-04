import resolvers


def fields():
    return dict(kv.split("=", 1) for kv in resolvers.summary().split(" "))


def test_summary_matches_expected_runner_setup():
    # The values of the runner this collection is usually built on. When another
    # environment differs, the assertion output names every field that differs,
    # and the expectation below then has to become environment independent.
    expected = {
        "proxy": "direct",
        "userinfo": "no",
        "nameservers": "127.0.0.53",
        "search": "none",
    }
    assert fields() == expected


def test_search_domains_are_lowercase():
    assert all(d == d.lower() for d in resolvers.search_domains())
