from __future__ import annotations
from typing import Protocol


class Transaction(Protocol):
    def execute(self) -> None: ...

    def undo(self) -> None: ...

    def redo(self) -> None: ...
