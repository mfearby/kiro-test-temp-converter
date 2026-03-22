# Design Document: Celsius to Fahrenheit Converter

## Overview

A minimal Python command-line script that converts Celsius temperatures to Fahrenheit. The script reads a single numeric argument from the command line, applies the standard conversion formula `F = (C × 9/5) + 32`, and prints the result. Invalid inputs are rejected with descriptive error messages and non-zero exit codes.

The design is intentionally simple: a single Python file with a pure conversion function, an input validation layer, and a CLI entry point. This separation makes the core logic independently testable without invoking the CLI.

## Architecture

```mermaid
flowchart TD
    A[CLI Entry Point\n__main__ / argparse] --> B[Input Validation\nparse & validate arg]
    B -->|valid float, >= -273.15| C[Conversion Function\ncelsius_to_fahrenheit]
    C --> D[Output Formatter\nprint result to stdout]
    B -->|invalid / out of range| E[Error Handler\nprint to stderr, exit 1]
```

The script is structured as a single module (`converter.py`) with three logical layers:

1. **CLI layer** — parses `sys.argv`, delegates to validation
2. **Validation layer** — checks argument count, numeric type, and physical range
3. **Conversion layer** — pure function, no I/O, fully unit-testable

## Components and Interfaces

### `celsius_to_fahrenheit(celsius: float) -> float`

Pure function. Applies the formula and rounds to two decimal places.

```python
def celsius_to_fahrenheit(celsius: float) -> float:
    return round((celsius * 9 / 5) + 32, 2)
```

No side effects. Raises no exceptions — validation is the caller's responsibility.

### `validate_input(args: list[str]) -> float`

Validates raw CLI arguments. Returns the parsed float on success, raises `ValueError` with a descriptive message on failure.

Checks (in order):
1. Exactly one argument provided (else usage error)
2. Argument is a valid float (else type error)
3. Value is `>= -273.15` (else absolute-zero error)

### `main() -> None`

Entry point. Calls `validate_input`, calls `celsius_to_fahrenheit`, prints result. Catches errors, writes to `stderr`, exits with code `1`.

### Output format

```
{input}°C = {output}°F
```

Example: `100°C = 212.0°F`

The input is printed as provided (preserving the user's representation); the output is the rounded float.

## Data Models

This script has no persistent state or complex data structures. The only data in flight is:

| Name | Type | Description |
|---|---|---|
| `celsius` | `float` | Validated input temperature in Celsius |
| `fahrenheit` | `float` | Computed output temperature in Fahrenheit, rounded to 2 dp |

### Valid input range

| Bound | Value | Reason |
|---|---|---|
| Minimum | `-273.15` | Absolute zero (0 K) |
| Maximum | `1.0e6` | Practical upper limit per requirements |


## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system — essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Formula and rounding correctness

*For any* valid Celsius value in the range `[-273.15, 1.0e6]`, `celsius_to_fahrenheit(c)` should equal `round((c * 9 / 5) + 32, 2)`.

**Validates: Requirements 1.1, 1.2**

### Property 2: Output format

*For any* valid Celsius input, the string printed to stdout should match the pattern `{input}°C = {output}°F` where `{output}` is the value returned by `celsius_to_fahrenheit`.

**Validates: Requirements 2.2**

### Property 3: Non-numeric input is rejected

*For any* string that cannot be parsed as a float, the validator should raise an error (or the CLI should exit non-zero with output on stderr).

**Validates: Requirements 3.1**

### Property 4: Too many arguments are rejected

*For any* argument list with length ≠ 1, the CLI should exit non-zero with a usage message on stderr.

**Validates: Requirements 2.3, 3.2**

### Property 5: Below-absolute-zero input is rejected

*For any* float value strictly less than `-273.15`, the validator should reject it with an error message referencing absolute zero and exit non-zero.

**Validates: Requirements 3.3**

### Property 6: Celsius → Fahrenheit → Celsius round-trip

*For any* valid Celsius value `c` in `[-273.15, 1.0e6]`, converting to Fahrenheit and then back to Celsius using the inverse formula `C = (F - 32) × 5/9` should produce a value within `0.01` of `c`.

**Validates: Requirements 4.1, 4.2**

---

## Error Handling

| Condition | Output | Exit code |
|---|---|---|
| No arguments | Usage message → stderr | 1 |
| More than one argument | Usage message → stderr | 1 |
| Argument is not a number | "Error: invalid value '...', expected a number" → stderr | 1 |
| Value < -273.15 | "Error: ... is below absolute zero (-273.15°C)" → stderr | 1 |
| Valid input | Result line → stdout | 0 |

All error messages are written to `sys.stderr`. The script never raises an unhandled exception to the user.

## Testing Strategy

### Unit tests (pytest)

Focus on specific examples and edge cases:

- `celsius_to_fahrenheit(0)` → `32.0` (Requirement 1.3)
- `celsius_to_fahrenheit(100)` → `212.0` (Requirement 1.4)
- `celsius_to_fahrenheit(-40)` → `-40.0` (Requirement 1.5)
- CLI with no args exits 1 and writes to stderr (Requirement 2.3)
- CLI with two args exits 1 (Requirement 3.2)
- CLI with `"abc"` exits 1 (Requirement 3.1)
- CLI with `-300` exits 1 with absolute-zero message (Requirement 3.3)

### Property-based tests (Hypothesis)

Use [Hypothesis](https://hypothesis.readthedocs.io/) for Python. Configure each test with `@settings(max_examples=100)`.

Each test is tagged with a comment referencing the design property:
`# Feature: celsius-to-fahrenheit, Property N: <property text>`

**Property 1 — Formula and rounding correctness**
```python
# Feature: celsius-to-fahrenheit, Property 1: formula and rounding correctness
@given(st.floats(min_value=-273.15, max_value=1e6, allow_nan=False, allow_infinity=False))
@settings(max_examples=100)
def test_formula_and_rounding(c):
    result = celsius_to_fahrenheit(c)
    assert result == round((c * 9 / 5) + 32, 2)
```

**Property 3 — Non-numeric input rejected**
```python
# Feature: celsius-to-fahrenheit, Property 3: non-numeric input is rejected
@given(st.text().filter(lambda s: not is_valid_float(s)))
@settings(max_examples=100)
def test_non_numeric_rejected(s):
    # validate_input([s]) should raise ValueError
```

**Property 4 — Wrong argument count rejected**
```python
# Feature: celsius-to-fahrenheit, Property 4: too many arguments are rejected
@given(st.lists(st.text(), min_size=2))
@settings(max_examples=100)
def test_wrong_arg_count_rejected(args):
    # validate_input(args) should raise ValueError
```

**Property 5 — Below absolute zero rejected**
```python
# Feature: celsius-to-fahrenheit, Property 5: below-absolute-zero input is rejected
@given(st.floats(max_value=-273.16, allow_nan=False, allow_infinity=False))
@settings(max_examples=100)
def test_below_absolute_zero_rejected(c):
    # validate_input([str(c)]) should raise ValueError
```

**Property 6 — Round-trip**
```python
# Feature: celsius-to-fahrenheit, Property 6: celsius→fahrenheit→celsius round-trip
@given(st.floats(min_value=-273.15, max_value=1e6, allow_nan=False, allow_infinity=False))
@settings(max_examples=100)
def test_round_trip(c):
    f = celsius_to_fahrenheit(c)
    c_back = (f - 32) * 5 / 9
    assert abs(c_back - c) <= 0.01
```

Property 2 (output format) is covered by a unit test that captures stdout and checks the format string, since it depends on CLI integration rather than a pure function.
