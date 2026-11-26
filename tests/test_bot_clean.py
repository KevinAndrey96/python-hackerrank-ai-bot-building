import pytest
from hypothesis import given
from hypothesis import strategies as st

from bot_building import Grid, GridError, Move, Position, next_clean_move, simulate_cleaning
from bot_building.bot_clean import nearest_dirty_cell

SAMPLE = Grid.parse(["b---d", "-d--d", "--dd-", "--d--", "----d"])


def test_hackerrank_sample_moves_towards_the_closest_dirt() -> None:
    assert next_clean_move(SAMPLE, Position(0, 0)) == Move.DOWN


def test_heads_for_the_nearest_cell_instead_of_the_first_one() -> None:
    grid = Grid.parse(["d----", "-----", "-----", "-----", "---bd"])

    assert next_clean_move(grid, Position(4, 3)) == Move.RIGHT


def test_cleans_when_standing_on_dirt() -> None:
    grid = Grid.parse(["---", "-d-", "---"])

    assert next_clean_move(grid, Position(1, 1)) == Move.CLEAN


def test_breaks_ties_in_row_major_order() -> None:
    grid = Grid.parse(["--d", "-b-", "d--"])

    assert nearest_dirty_cell(grid, Position(1, 1)) == Position(0, 2)


def test_sample_board_is_cleaned_with_one_clean_per_dirty_cell() -> None:
    run = simulate_cleaning(SAMPLE, Position(0, 0))

    assert not list(run.final_grid.find_all("d"))
    assert run.moves.count(Move.CLEAN) == 7
    assert len(run.moves) == 22


def test_rejects_clean_boards_and_outside_positions() -> None:
    clean = Grid.parse(["b--", "---"])
    with pytest.raises(GridError, match="already clean"):
        next_clean_move(clean, Position(0, 0))
    with pytest.raises(GridError, match="outside"):
        next_clean_move(SAMPLE, Position(5, 5))


def test_simulation_stops_at_the_turn_budget() -> None:
    with pytest.raises(GridError, match="not clean after 3 turns"):
        simulate_cleaning(SAMPLE, Position(0, 0), max_turns=3)


@st.composite
def dirty_boards(draw: st.DrawFn) -> tuple[Grid, Position]:
    height = draw(st.integers(min_value=1, max_value=12))
    width = draw(st.integers(min_value=1, max_value=12))
    cells = draw(st.lists(st.booleans(), min_size=height * width, max_size=height * width))
    rows = [
        "".join("d" if cells[r * width + c] else "-" for c in range(width)) for r in range(height)
    ]
    bot = Position(draw(st.integers(0, height - 1)), draw(st.integers(0, width - 1)))

    return Grid.parse(rows), bot


@given(dirty_boards())
def test_any_rectangular_board_ends_clean_within_a_tour_bound(board: tuple[Grid, Position]) -> None:
    grid, bot = board
    dirty = len(list(grid.find_all("d")))
    run = simulate_cleaning(grid, bot)

    assert not list(run.final_grid.find_all("d"))
    assert run.moves.count(Move.CLEAN) == dirty
    assert len(run.moves) <= dirty * (grid.height + grid.width - 1) + dirty
