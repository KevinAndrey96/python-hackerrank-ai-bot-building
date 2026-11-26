import pytest
from hypothesis import given
from hypothesis import strategies as st

from bot_building import Grid, GridError, Move, Position, next_move_to_princess, path_to_princess


def board(size: int, bot: Position, princess: Position) -> Grid:
    rows = [["-"] * size for _ in range(size)]
    rows[princess.row][princess.column] = "p"
    if bot != princess:
        rows[bot.row][bot.column] = "m"

    return Grid.parse("".join(row) for row in rows)


def test_hackerrank_sample_for_part_one() -> None:
    grid = Grid.parse(["---", "-m-", "p--"])

    assert path_to_princess(grid) == [Move.DOWN, Move.LEFT]


@given(st.integers(min_value=1, max_value=49).map(lambda half: 2 * half + 1), st.data())
def test_part_one_rescues_the_princess_in_any_corner(size: int, data: st.DataObject) -> None:
    corner = data.draw(
        st.sampled_from(
            [
                Position(0, 0),
                Position(0, size - 1),
                Position(size - 1, 0),
                Position(size - 1, size - 1),
            ]
        )
    )
    center = Position(size // 2, size // 2)
    path = path_to_princess(board(size, center, corner))

    assert len(path) == size - 1
    position = center
    for move in path:
        position = position.moved(move)
    assert position == corner


def test_hackerrank_sample_for_part_two() -> None:
    grid = Grid.parse(["-----", "-----", "p--m-", "-----", "-----"])

    assert next_move_to_princess(grid, Position(2, 3)) == Move.LEFT


@given(st.integers(min_value=2, max_value=30), st.data())
def test_part_two_reaches_the_princess_one_turn_at_a_time(size: int, data: st.DataObject) -> None:
    cells = st.builds(Position, st.integers(0, size - 1), st.integers(0, size - 1))
    princess = data.draw(cells)
    bot = data.draw(cells.filter(lambda cell: cell != princess))
    grid = board(size, bot, princess)
    distance = bot.distance(princess)

    turns = 0
    while bot != princess:
        bot = bot.moved(next_move_to_princess(grid, bot))
        turns += 1
    assert turns == distance


def test_rejects_non_square_boards_and_outside_positions() -> None:
    with pytest.raises(GridError, match="square"):
        path_to_princess(Grid.parse(["m--", "--p"]))
    with pytest.raises(GridError, match="outside"):
        next_move_to_princess(Grid.parse(["---", "-m-", "p--"]), Position(3, 0))
