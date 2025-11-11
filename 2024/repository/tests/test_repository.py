from __future__ import annotations
from repository import Repository


class StubRepository(Repository[int]):
    def __init__(self) -> None:
        self._items = {1: 1}

    def get(self, id: int) -> int:
        return self._items[id]

    def get_all(self) -> list[int]:
        return list(self._items.values())

    def add(self, **kwargs: object) -> None:
        value = int(kwargs.get("value", 0))
        self._items[value] = value

    def update(self, id: int, **kwargs: object) -> None:
        if id in self._items:
            self._items[id] = int(kwargs.get("value", id))

    def delete(self, id: int) -> None:
        self._items.pop(id, None)


def test__stub_repository__returns_value__success() -> None:
    repo = StubRepository()
    assert repo.get(1) == 1
