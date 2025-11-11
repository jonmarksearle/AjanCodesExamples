from __future__ import annotations
from money import Money


def test__money__addition__success() -> None:
    balance = Money.mint(10)
    delta = Money.mint(2.5)
    assert str(balance + delta) == "$12.50"
