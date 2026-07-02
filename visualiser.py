"""Grid visualisation using Pygame."""


class GridVisualiser:
    """Renders a pathfinding grid and highlights paths."""

    def __init__(self, grid, cell_size: int = 40):
        """Initialise the visualiser.

        Args:
            grid: 2D list where 0 is open and 1 is wall.
            cell_size: Pixel size of each cell.
        """
        raise NotImplementedError("TODO: implement GridVisualiser.__init__")

    def draw(self, path=None, explored=None):
        """Draw the grid, optionally highlighting a path and explored cells.

        Args:
            path: List of (row, col) representing the solution path.
            explored: Set of (row, col) cells visited during search.
        """
        raise NotImplementedError("TODO: implement GridVisualiser.draw")
