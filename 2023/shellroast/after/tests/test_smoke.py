from __future__ import annotations
from shell import api


def test_encode_roundtrip() -> None:
    encoded = api.encode("hello", "base64")
    decoded = api.decode(encoded, "base64")
    assert decoded == "hello"
