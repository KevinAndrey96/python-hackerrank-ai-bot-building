import io
import subprocess
import sys

import pytest

from bot_building.cli import main


def run(challenge: str, text: str) -> tuple[int, str]:
    output = io.StringIO()
    status = main([challenge], stdin=io.StringIO(text), stdout=output)

    return status, output.getvalue()


@pytest.mark.parametrize(
    ("challenge", "text", "expected"),
    [
        ("save-princess", "3\n---\n-m-\np--\n", "DOWN\nLEFT\n"),
        ("save-princess-2", "5\n2 3\n-----\n-----\np--m-\n-----\n-----\n", "LEFT\n"),
        ("bot-clean", "0 0\nb---d\n-d--d\n--dd-\n--d--\n----d\n", "DOWN\n"),
        ("bot-clean-large", "0 1\n4 5\n-b--d\n-d--d\n--dd-\n--d--\n", "DOWN\n"),
    ],
)
def test_answers_each_challenge_in_the_judge_format(
    challenge: str, text: str, expected: str
) -> None:
    assert run(challenge, text) == (0, expected)


@pytest.mark.parametrize(
    ("challenge", "text"),
    [("save-princess", "x\n"), ("bot-clean", "0\n"), ("save-princess", "3\n---\n---\n---\n")],
)
def test_reports_invalid_input_with_exit_code_two(
    challenge: str, text: str, capsys: pytest.CaptureFixture[str]
) -> None:
    assert run(challenge, text) == (2, "")
    assert "entrada inválida" in capsys.readouterr().err


def test_module_entry_point_reads_stdin() -> None:
    completed = subprocess.run(
        [sys.executable, "-m", "bot_building", "save-princess"],
        input="3\np--\n-m-\n---\n",
        capture_output=True,
        text=True,
        check=True,
    )

    assert completed.stdout == "UP\nLEFT\n"
