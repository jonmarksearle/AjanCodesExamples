from __future__ import annotations
from typing import Any, Protocol


class Config(Protocol):
    def get(self, key: str) -> Any | None: ...
