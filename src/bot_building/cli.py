"""Command line entry point that speaks the HackerRank stdin format."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Callable, Sequence
from typing import TextIO

from bot_building.bot_clean import next_clean_move
from bot_building.grid import Grid, GridError, Position
from bot_building.save_princess import next_move_to_princess, path_to_princess


def _save_princess(lines: list[str]) -> list[str]:
    size = int(lines[0])

    return [str(move) for move in path_to_princess(Grid.parse(lines[1 : 1 + size]))]


def _save_princess_2(lines: list[str]) -> list[str]:
    size = int(lines[0])
    row, column = (int(value) for value in lines[1].split())
    grid = Grid.parse(lines[2 : 2 + size])

    return [str(next_move_to_princess(grid, Position(row, column)))]


def _bot_clean(lines: list[str]) -> list[str]:
    row, column = (int(value) for value in lines[0].split())
    grid = Grid.parse(lines[1:6])

    return [str(next_clean_move(grid, Position(row, column)))]


def _bot_clean_large(lines: list[str]) -> list[str]:
    row, column = (int(value) for value in lines[0].split())
    height, _width = (int(value) for value in lines[1].split())
    grid = Grid.parse(lines[2 : 2 + height])

    return [str(next_clean_move(grid, Position(row, column)))]


CHALLENGES: dict[str, Callable[[list[str]], list[str]]] = {
    "save-princess": _save_princess,
    "save-princess-2": _save_princess_2,
    "bot-clean": _bot_clean,
    "bot-clean-large": _bot_clean_large,
}


def main(
    argv: Sequence[str] | None = None,
    stdin: TextIO | None = None,
    stdout: TextIO | None = None,
) -> int:
    """Reads one challenge input from stdin and prints the bot's answer."""
    parser = argparse.ArgumentParser(
        prog="bot-building",
        description="Retos Bot Building de HackerRank leídos desde la entrada estándar.",
    )
    parser.add_argument("challenge", choices=sorted(CHALLENGES), help="reto a resolver")
    arguments = parser.parse_args(argv)
    source = stdin or sys.stdin
    target = stdout or sys.stdout

    lines = [line for line in source.read().splitlines() if line.strip()]
    try:
        answer = CHALLENGES[arguments.challenge](lines)
    except (GridError, ValueError, IndexError) as error:
        print(f"entrada inválida: {error}", file=sys.stderr)

        return 2
    target.write("\n".join(answer) + "\n")

    return 0
