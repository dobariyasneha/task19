import pytest

from ci_demo.cli import run


def test_run_ok(capsys: pytest.CaptureFixture[str]) -> None:
    assert run(["6", "/", "3"]) == 0
    assert "2.0" in capsys.readouterr().out


def test_run_bad_usage() -> None:
    assert run(["1"]) == 2


def test_run_bad_number() -> None:
    assert run(["x", "+", "1"]) == 1


def test_run_divide_by_zero() -> None:
    assert run(["1", "/", "0"]) == 1
