"""BotClean and BotClean Large.

The judge shows the bot ``b`` the whole board, where ``d`` marks dirty cells
and ``-`` clean ones, and asks for one move per turn. Each turn the bot heads
for the nearest dirty cell by Manhattan distance and cleans it on arrival;
ties go to the first cell in row-major order so the policy is deterministic.
On a grid every move costs the same, so this greedy nearest-neighbour tour is
the standard policy for the challenge (finding the optimal order would be a
travelling salesman problem).
"""

from __future__ import annotations

from dataclasses import dataclass

from bot_building.grid import Grid, GridError, Move, Position, step_towards

DIRTY = "d"
CLEAN = "-"
BOT = "b"


def nearest_dirty_cell(grid: Grid, bot: Position) -> Position | None:
    """Closest dirty cell to the bot, or None when the board is clean."""
    if bot_cell_is_dirty(grid, bot):
        return bot
    dirty = list(grid.find_all(DIRTY))
    if not dirty:
        return None

    return min(dirty, key=lambda cell: (bot.distance(cell), cell))


def bot_cell_is_dirty(grid: Grid, bot: Position) -> bool:
    """The judge draws the bot over its cell, so ``d`` under it means dirty."""
    return grid[bot] == DIRTY


def next_clean_move(grid: Grid, bot: Position) -> Move:
    """Next move of the greedy cleaning policy."""
    if not grid.contains(bot):
        raise GridError(f"bot position {bot} is outside the grid")
    target = nearest_dirty_cell(grid, bot)
    if target is None:
        raise GridError("board is already clean")
    if target == bot:
        return Move.CLEAN

    return step_towards(bot, target)


@dataclass(frozen=True, slots=True)
class CleaningRun:
    """Outcome of playing the policy until the board is clean."""

    moves: tuple[Move, ...]
    final_grid: Grid


def simulate_cleaning(grid: Grid, bot: Position, max_turns: int = 10_000) -> CleaningRun:
    """Plays the policy turn by turn, the way the judge does."""
    moves: list[Move] = []
    while any(True for _ in grid.find_all(DIRTY)):
        if len(moves) >= max_turns:
            raise GridError(f"board not clean after {max_turns} turns")
        move = next_clean_move(grid, bot)
        moves.append(move)
        if move is Move.CLEAN:
            grid = grid.replaced(bot, CLEAN)
        else:
            bot = bot.moved(move)

    return CleaningRun(tuple(moves), grid)
