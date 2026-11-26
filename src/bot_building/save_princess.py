"""Bot saves princess, parts 1 and 2.

Part 1: the bot ``m`` starts at the center of an odd N x N grid and the
princess ``p`` waits in one of the corners; print every move to reach her.

Part 2: the bot is anywhere on the grid and the judge calls the program once
per turn; print only the next move.
"""

from __future__ import annotations

from bot_building.grid import Grid, GridError, Move, Position, shortest_path, step_towards

BOT = "m"
PRINCESS = "p"


def path_to_princess(grid: Grid) -> list[Move]:
    """Complete shortest path from the bot to the princess (part 1)."""
    _require_square(grid)

    return shortest_path(grid.find(BOT), grid.find(PRINCESS))


def next_move_to_princess(grid: Grid, bot: Position) -> Move:
    """Next move of a shortest path from bot to the princess (part 2)."""
    _require_square(grid)
    if not grid.contains(bot):
        raise GridError(f"bot position {bot} is outside the grid")

    return step_towards(bot, grid.find(PRINCESS))


def _require_square(grid: Grid) -> None:
    if grid.height != grid.width:
        raise GridError(f"grid must be square, got {grid.height} x {grid.width}")
