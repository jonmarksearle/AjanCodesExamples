from __future__ import annotations

import time
from typing import Protocol


class Game(Protocol):
    def update(self) -> None: ...

    @property
    def raw_grid(self) -> list[list[int]]: ...


def visualize_console(game: Game, generations: int, sleep_time: float) -> None:
    for generation in range(1, generations):
        game.update()
        print(f"Generation {generation}:\n")
        print(game)
        time.sleep(sleep_time)
