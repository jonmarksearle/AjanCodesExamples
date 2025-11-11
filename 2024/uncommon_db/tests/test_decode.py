from __future__ import annotations
from redis_example import _decode


def test__decode__handles_bytes__success() -> None:
    assert _decode(b"42") == "42"
