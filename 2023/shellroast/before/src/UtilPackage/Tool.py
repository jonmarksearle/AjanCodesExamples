from __future__ import annotations
from dataclasses import dataclass


@dataclass
class Tool:
    Name: str
    FunctionMapping: dict
