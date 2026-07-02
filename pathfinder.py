"""Pathfinding algorithms: BFS, DFS, and A*."""

from typing import List, Tuple, Optional, Dict

Grid = List[List[int]]  # 0 = open, 1 = wall
Point = Tuple[int, int]


def bfs(grid: Grid, start: Point, goal: Point) -> Optional[List[Point]]:
    """Find shortest path using Breadth-First Search.

    Args:
        grid: 2D grid where 0 is open and 1 is wall.
        start: (row, col) start position.
        goal: (row, col) goal position.

    Returns:
        List of (row, col) from start to goal, or None if no path.
    """
    raise NotImplementedError("TODO: implement BFS pathfinding")


def dfs(grid: Grid, start: Point, goal: Point) -> Optional[List[Point]]:
    """Find a path using Depth-First Search.

    Args:
        grid: 2D grid where 0 is open and 1 is wall.
        start: (row, col) start position.
        goal: (row, col) goal position.

    Returns:
        List of (row, col) from start to goal, or None if no path.
    """
    raise NotImplementedError("TODO: implement DFS pathfinding")


def astar(grid: Grid, start: Point, goal: Point) -> Optional[List[Point]]:
    """Find shortest path using A* with Manhattan distance heuristic.

    Args:
        grid: 2D grid where 0 is open and 1 is wall.
        start: (row, col) start position.
        goal: (row, col) goal position.

    Returns:
        List of (row, col) from start to goal, or None if no path.
    """
    raise NotImplementedError("TODO: implement A* pathfinding")
