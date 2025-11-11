from __future__ import annotations
from typing import Callable, Dict, Any


def main() -> None:
    ns: Dict[str, Any] = {}
    exec("def add(x, y): return x + y", ns)
    add: Callable[[int, int], int] = ns["add"]

    print(add(3, 4))  # 7


if __name__ == "__main__":
    main()
