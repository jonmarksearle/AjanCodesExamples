from __future__ import annotations
from rate_limiter import RateLimit


def test__rate_limit__dataclass__success() -> None:
    assert RateLimit(max_calls=1, period=2).max_calls == 1
