"""Entry point for the functional programming examples."""

from __future__ import annotations

from typing import Iterable


def transform_and_sort(data: Iterable[int]) -> list[int]:
    """Double each element, add ten, and return a sorted list."""

    transformed = [value * 2 + 10 for value in data]
    return sorted(transformed)


def main() -> None:
    result = transform_and_sort([1, 5, 3, 4, 2])
    print(result)


if __name__ == "__main__":
    main()
