from __future__ import annotations
from relationship import UserAuth


def test__user_auth__password_roundtrip__success() -> None:
    auth = UserAuth(username="user", email="user@example.com")
    auth.set_password("s3cret")
    assert auth.check_password("s3cret") is True
