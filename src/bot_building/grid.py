"""Grid parsing and geometry shared by every bot."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from enum import StrEnum


class Move(StrEnum):
    """Actions accepted by the HackerRank judges."""

    UP = "UP"
    DOWN = "DOWN"
    LEFT = "LEFT"
    RIGHT = "RIGHT"
    CLEAN = "CLEAN"


@dataclass(frozen=True, slots=True, order=True)
class Position:
    """Zero-based row and column of a cell."""

    row: int
    column: int

    def distance(self, other: Position) -> int:
        """Manhattan distance, the number of moves between two cells."""
        return abs(self.row - other.row) + abs(self.column - other.column)

    def moved(self, move: Move) -> Position:
        """Cell reached after one move; CLEAN keeps the bot in place."""
        row_delta, column_delta = _DELTAS[move]

        return Position(self.row + row_delta, self.column + column_delta)


_DELTAS: dict[Move, tuple[int, int]] = {
    Move.UP: (-1, 0),
    Move.DOWN: (1, 0),
    Move.LEFT: (0, -1),
    Move.RIGHT: (0, 1),
    Move.CLEAN: (0, 0),
}


class GridError(ValueError):
    """Raised when a board does not follow the challenge format."""


@dataclass(frozen=True, slots=True)
class Grid:
    """Immutable rectangular board of single-character cells."""

    rows: tuple[str, ...]

    @classmethod
    def parse(cls, lines: Iterable[str]) -> Grid:
        """Builds a grid from text lines, ignoring surrounding whitespace."""
        rows = tuple(line.strip() for line in lines)
        if not rows or not rows[0]:
            raise GridError("grid is empty")
        width = len(rows[0])
        if any(len(row) != width for row in rows):
            raise GridError("grid rows must all have the same width")

        return cls(rows)

    @property
    def height(self) -> int:
        return len(self.rows)

    @property
    def width(self) -> int:
        return len(self.rows[0])

    def __getitem__(self, position: Position) -> str:
        return self.rows[position.row][position.column]

    def contains(self, position: Position) -> bool:
        return 0 <= position.row < self.height and 0 <= position.column < self.width

    def find_all(self, symbol: str) -> Iterator[Position]:
        """Every cell holding symbol, in row-major order."""
        for row_index, row in enumerate(self.rows):
            for column_index, cell in enumerate(row):
                if cell == symbol:
                    yield Position(row_index, column_index)

    def find(self, symbol: str) -> Position:
        """The single cell holding symbol."""
        matches = list(self.find_all(symbol))
        if len(matches) != 1:
            raise GridError(f"expected exactly one {symbol!r} on the grid, found {len(matches)}")

        return matches[0]

    def replaced(self, position: Position, symbol: str) -> Grid:
        """Copy of the grid with one cell changed."""
        row = self.rows[position.row]
        updated = row[: position.column] + symbol + row[position.column + 1 :]

        return Grid((*self.rows[: position.row], updated, *self.rows[position.row + 1 :]))


def step_towards(origin: Position, target: Position) -> Move:
    """First move of a shortest path, closing the row gap before the column gap."""
    if origin.row < target.row:
        return Move.DOWN
    if origin.row > target.row:
        return Move.UP
    if origin.column < target.column:
        return Move.RIGHT
    if origin.column > target.column:
        return Move.LEFT
    raise GridError("origin and target are the same cell")


def shortest_path(origin: Position, target: Position) -> list[Move]:
    """Every move of a Manhattan shortest path from origin to target."""
    vertical = Move.DOWN if target.row > origin.row else Move.UP
    horizontal = Move.RIGHT if target.column > origin.column else Move.LEFT

    return [vertical] * abs(target.row - origin.row) + [horizontal] * abs(
        target.column - origin.column
    )
