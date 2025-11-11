from __future__ import annotations
import random
from dataclasses import astuple, dataclass
from typing import cast

from py_wanderer import ALGORITHMS, HEURISTICS, Heuristic, Maze, PathfindingAlgorithm

SolvingStrategy = tuple[PathfindingAlgorithm, Heuristic]
SolvingStrategies = tuple[SolvingStrategy, ...]
PathSolutions = list[tuple[str, list[tuple[int, int]]]]


@dataclass
class MazeConfig:
    seed: int
    width: int
    height: int
    num_rooms: int
    room_size_range: tuple[int, int]
    solving_strategies: SolvingStrategies = ((ALGORITHMS[0], HEURISTICS[0]),)

    def __hash__(self) -> int:
        return hash(astuple(self))


def generate_maze(
    seed: int,
    width: int,
    height: int,
    num_rooms: int,
    room_size_range: tuple[int, int],
) -> Maze:
    width += width % 2 == 0
    height += height % 2 == 0
    start, end = (1, 1), (height - 2, width - 2)
    state = random.getstate()
    random.seed(seed)
    maze = Maze(width, height, start, end, num_rooms, room_size_range).generate()
    random.setstate(state)
    return maze


def solve_maze(maze: Maze, strategies: SolvingStrategies) -> PathSolutions:
    return cast(PathSolutions, maze.solve_many(list(strategies)))
