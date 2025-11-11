from __future__ import annotations


def title_case(value: str) -> str:
    return value.replace("_", " ").replace("-", " ").capitalize()
