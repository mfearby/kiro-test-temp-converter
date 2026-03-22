import sys
from unittest.mock import patch
import pytest

from converter import celsius_to_fahrenheit, main, validate_input


# Task 2.1 — Unit tests for celsius_to_fahrenheit

def test_freezing_point():
    assert celsius_to_fahrenheit(0) == 32.0

def test_boiling_point():
    assert celsius_to_fahrenheit(100) == 212.0

def test_intersection_point():
    assert celsius_to_fahrenheit(-40) == -40.0


# Task 2.2 — Unit tests for CLI error paths

def test_no_args_exits_1(capsys):
    with patch("sys.argv", ["converter.py"]):
        with pytest.raises(SystemExit) as exc:
            main()
    assert exc.value.code == 1
    assert capsys.readouterr().err != ""

def test_two_args_exits_1():
    with patch("sys.argv", ["converter.py", "10", "20"]):
        with pytest.raises(SystemExit) as exc:
            main()
    assert exc.value.code == 1

def test_non_numeric_arg_exits_1(capsys):
    with patch("sys.argv", ["converter.py", "abc"]):
        with pytest.raises(SystemExit) as exc:
            main()
    assert exc.value.code == 1
    assert capsys.readouterr().err != ""

def test_below_absolute_zero_exits_1(capsys):
    with patch("sys.argv", ["converter.py", "-300"]):
        with pytest.raises(SystemExit) as exc:
            main()
    assert exc.value.code == 1
    stderr = capsys.readouterr().err
    assert "absolute zero" in stderr.lower()


# Task 2.3 — Unit test for output format

def test_output_format(capsys):
    with patch("sys.argv", ["converter.py", "100"]):
        main()
    out = capsys.readouterr().out.strip()
    assert out == "100°C = 212.0°F"
