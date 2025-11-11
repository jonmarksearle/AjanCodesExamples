from __future__ import annotations
from py_wanderer import ALGORITHMS, HEURISTICS

from utils import generate_maze, solve_maze


def test__solve_maze__returns_path__success() -> None:
    maze = generate_maze(0, 11, 11, 0, (3, 6))
    strategies = ((ALGORITHMS[0], HEURISTICS[0]),)
    paths = solve_maze(maze, strategies)
    assert paths[0][0]
