import pytest
from hypothesis import given
from hypothesis import strategies as st

from bot_building import Grid, GridError, Move, Position, shortest_path, step_towards

coordinates = st.integers(min_value=0, max_value=30)
positions = st.builds(Position, coordinates, coordinates)


def test_parse_strips_whitespace_and_exposes_dimensions() -> None:
    grid = Grid.parse(["  b--  ", "-d-", "---\n"])

    assert (grid.height, grid.width) == (3, 3)
    assert grid[Position(1, 1)] == "d"


@pytest.mark.parametrize(
    ("lines", "message"),
    [([], "empty"), ([""], "empty"), (["---", "--"], "same width")],
)
def test_parse_rejects_malformed_boards(lines: list[str], message: str) -> None:
    with pytest.raises(GridError, match=message):
        Grid.parse(lines)


def test_find_requires_exactly_one_symbol() -> None:
    grid = Grid.parse(["p-p", "---", "-m-"])

    assert grid.find("m") == Position(2, 1)
    with pytest.raises(GridError, match="found 2"):
        grid.find("p")
    with pytest.raises(GridError, match="found 0"):
        grid.find("x")


def test_replaced_returns_a_new_grid() -> None:
    grid = Grid.parse(["dd", "dd"])
    cleaned = grid.replaced(Position(1, 0), "-")

    assert cleaned.rows == ("dd", "-d")
    assert grid.rows == ("dd", "dd")


def test_contains_checks_both_axes() -> None:
    grid = Grid.parse(["---", "---"])

    assert grid.contains(Position(1, 2))
    assert not grid.contains(Position(2, 0))
    assert not grid.contains(Position(0, -1))


def test_clean_does_not_move_the_bot() -> None:
    assert Position(3, 4).moved(Move.CLEAN) == Position(3, 4)


def test_step_towards_rejects_reaching_the_same_cell() -> None:
    with pytest.raises(GridError, match="same cell"):
        step_towards(Position(1, 1), Position(1, 1))


@given(positions, positions)
def test_shortest_path_has_manhattan_length_and_reaches_the_target(
    origin: Position, target: Position
) -> None:
    path = shortest_path(origin, target)
    position = origin
    for move in path:
        position = position.moved(move)

    assert position == target
    assert len(path) == origin.distance(target)


@given(positions, positions)
def test_step_towards_always_gets_one_cell_closer(origin: Position, target: Position) -> None:
    if origin == target:
        return
    assert origin.moved(step_towards(origin, target)).distance(target) == (
        origin.distance(target) - 1
    )
