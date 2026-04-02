import sys
from unittest.mock import patch
import pytest

from converter import celsius_to_fahrenheit, fahrenheit_to_celsius, main, validate_input, validate_fahrenheit_input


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
    assert exc.value.code == 2
    assert capsys.readouterr().err != ""

def test_two_args_exits_1():
    with patch("sys.argv", ["converter.py", "10", "20"]):
        with pytest.raises(SystemExit) as exc:
            main()
    assert exc.value.code == 2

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


# Task 3 — Property-based tests (Hypothesis)

from hypothesis import given, settings
import hypothesis.strategies as st


def is_valid_float(s):
    try:
        float(s)
        return True
    except (ValueError, TypeError):
        return False


# Feature: celsius-to-fahrenheit, Property 1: formula and rounding correctness
# Validates: Requirements 1.1, 1.2
@given(st.floats(min_value=-273.15, max_value=1e6, allow_nan=False, allow_infinity=False))
@settings(max_examples=100)
def test_formula_and_rounding(c):
    result = celsius_to_fahrenheit(c)
    assert result == round((c * 9 / 5) + 32, 2)


# Feature: celsius-to-fahrenheit, Property 3: non-numeric input is rejected
# Validates: Requirements 3.1
@given(st.text().filter(lambda s: not is_valid_float(s)))
@settings(max_examples=100)
def test_non_numeric_rejected(s):
    with pytest.raises(ValueError):
        validate_input([s])


# Feature: celsius-to-fahrenheit, Property 4: too many arguments are rejected
# Validates: Requirements 2.3, 3.2
@given(st.lists(st.text(), min_size=2))
@settings(max_examples=100)
def test_wrong_arg_count_rejected(args):
    with pytest.raises(ValueError):
        validate_input(args)


# Feature: celsius-to-fahrenheit, Property 5: below-absolute-zero input is rejected
# Validates: Requirements 3.3
@given(st.floats(max_value=-273.16, allow_nan=False, allow_infinity=False))
@settings(max_examples=100)
def test_below_absolute_zero_rejected(c):
    with pytest.raises(ValueError):
        validate_input([str(c)])


# Feature: celsius-to-fahrenheit, Property 6: celsius→fahrenheit→celsius round-trip
# Validates: Requirements 4.1, 4.2
@given(st.floats(min_value=-273.15, max_value=1e6, allow_nan=False, allow_infinity=False))
@settings(max_examples=100)
def test_round_trip(c):
    f = celsius_to_fahrenheit(c)
    c_back = (f - 32) * 5 / 9
    assert abs(c_back - c) <= 0.01


# Task 4.1 — Unit tests for invalid Fahrenheit inputs

# Validates: Requirements 3.1
def test_fahrenheit_non_numeric_exits_nonzero(capsys):
    with patch("sys.argv", ["converter.py", "-f", "abc"]):
        with pytest.raises(SystemExit) as exc:
            main()
    assert exc.value.code != 0
    assert capsys.readouterr().err != ""


# Validates: Requirements 3.3
def test_fahrenheit_below_absolute_zero_exits_nonzero(capsys):
    with patch("sys.argv", ["converter.py", "-f", "-500"]):
        with pytest.raises(SystemExit) as exc:
            main()
    assert exc.value.code != 0
    stderr = capsys.readouterr().err
    assert "absolute zero" in stderr.lower()


# Feature: bidirectional-temperature-conversion, Property 6: F→C→F round-trip accuracy
# Validates: Requirements 5.1, 5.2
@given(st.floats(min_value=-459.67, max_value=1.8e6, allow_nan=False, allow_infinity=False))
@settings(max_examples=100)
def test_fahrenheit_round_trip(f):
    celsius = fahrenheit_to_celsius(f)
    assert abs((celsius * 9 / 5) + 32 - f) <= 0.01
