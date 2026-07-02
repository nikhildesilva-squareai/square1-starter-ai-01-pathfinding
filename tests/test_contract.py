"""Contract tests for pathfinding algorithms."""
import pytest
from pathfinder import bfs, dfs, astar

GRID = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0],
]

def test_bfs_finds_path():
    path = bfs(GRID, (0, 0), (2, 2))
    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (2, 2)

def test_dfs_finds_path():
    path = dfs(GRID, (0, 0), (2, 2))
    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (2, 2)

def test_astar_finds_path():
    path = astar(GRID, (0, 0), (2, 2))
    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (2, 2)
