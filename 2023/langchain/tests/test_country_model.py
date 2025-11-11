from __future__ import annotations
from main import Country


def test__country_model__stores_fields__success() -> None:
    country = Country(name="Netherlands", capital="Amsterdam")
    assert country.capital == "Amsterdam"
