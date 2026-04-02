# Design Document: Bidirectional Temperature Conversion

## Overview

This design extends `converter.py` to support Fahrenheit-to-Celsius (F→C) conversion in addition to the existing Celsius-to-Fahrenheit (C→F) path. The change is additive: a new optional CLI flag (`--fahrenheit` / `-f`) selects the F→C direction; omitting the flag preserves the existing C→F behaviour exactly.

The implementation stays within the single-file structure of `converter.py` and its companion `test_converter.py`, keeping the footprint minimal.

## Architecture

The script follows a simple linear flow:

```mermaid
flowchart TD
    A[sys.argv] --> B{--fahrenheit / -f present?}
    B -- yes --> C[validate_fahrenheit_input]
    B -- no  --> D[validate_input  existing]
    C --> E[fahrenheit_to_celsius]
    D --> F[celsius_to_fahrenheit  existing]
    E --> G[print F→C result]
    F --> H[print C→F result  existing]
```

No external dependencies are introduced. `argparse` from the standard library replaces the current manual `sys.argv` slicing so that flag parsing is handled cleanly.

## Components and Interfaces

### New function: `fahrenheit_to_celsius`

```python
def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius, rounded to 2 decimal places."""
    return round((fahrenheit - 32) * 5 / 9, 2)
```

### New function: `validate_fahrenheit_input`

Mirrors the existing `validate_input` but applies the Fahrenheit absolute-zero bound (`-459.67`).

```python
def validate_fahrenheit_input(value_str: str) -> float:
    """Parse and validate a Fahrenheit value string."""
    try:
        value = float(value_str)
    except ValueError:
        raise ValueError(f"Error: invalid value '{value_str}', expected a number")
    if value < -459.67:
        raise ValueError(f"Error: {value_str} is below absolute zero (-459.67°F)")
    return value
```

### Updated `main`

`main` gains an `argparse`-based parser that:
- accepts a positional `temperature` argument
- accepts an optional `-f` / `--fahrenheit` flag
- routes to the appropriate conversion function
- prints in the correct format for each direction

The existing `validate_input` and `celsius_to_fahrenheit` functions are **unchanged**.

## Data Models

No persistent data or new data structures are introduced. All state is local to a single invocation:

| Name | Type | Description |
|---|---|---|
| `temperature` | `float` | Parsed input value (C or F depending on flag) |
| `fahrenheit_mode` | `bool` | `True` when `-f`/`--fahrenheit` flag is present |
| `result` | `float` | Converted output value, rounded to 2 dp |

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system — essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*


### Property 1: F→C formula and rounding correctness

*For any* valid Fahrenheit value in the range `[-459.67, 1.8e6]`, `fahrenheit_to_celsius(f)` must equal `round((f - 32) * 5 / 9, 2)`.

**Validates: Requirements 1.1, 1.2**

### Property 2: F→C output format

*For any* valid Fahrenheit input passed with the `-f` flag, the line printed to stdout must match the pattern `{input}°F = {output}°C` where `output` is the correctly rounded Celsius value.

**Validates: Requirements 2.2**

### Property 3: C→F backward compatibility invariant

*For any* valid Celsius input passed without the `-f` flag, the output must be identical to what the pre-existing script produced — format `{input}°C = {output}°F` with the same rounding.

**Validates: Requirements 2.3, 4.1**

### Property 4: Non-numeric Fahrenheit input is rejected

*For any* string that cannot be parsed as a float, passing it as the temperature argument with `-f` must cause the script to exit with a non-zero code and print a message to stderr.

**Validates: Requirements 3.1**

### Property 5: Below-absolute-zero Fahrenheit input is rejected

*For any* float value strictly less than `-459.67`, passing it as the temperature argument with `-f` must cause the script to exit with a non-zero code and print an error mentioning absolute zero.

**Validates: Requirements 3.3**

### Property 6: F→C→F round-trip accuracy

*For any* valid Fahrenheit value `f` in `[-459.67, 1.8e6]`, converting to Celsius via `fahrenheit_to_celsius(f)` and then back to Fahrenheit via `(c * 9/5) + 32` must yield a value within `0.01` of the original `f`.

**Validates: Requirements 5.1, 5.2**

## Error Handling

| Condition | Output | Exit code |
|---|---|---|
| No temperature argument supplied | Usage message → stderr | 1 |
| More than one positional argument | Usage message → stderr (argparse) | 2 |
| Non-numeric temperature string | `Error: invalid value '...' expected a number` → stderr | 1 |
| Celsius below `-273.15` (no flag) | `Error: ... is below absolute zero (-273.15°C)` → stderr | 1 |
| Fahrenheit below `-459.67` (with `-f`) | `Error: ... is below absolute zero (-459.67°F)` → stderr | 1 |

`argparse` handles the "missing positional" and "too many arguments" cases automatically, so no custom logic is needed for those paths.

## Testing Strategy

### Unit tests (added to `test_converter.py`)

Focus on concrete examples and error conditions:

- `fahrenheit_to_celsius(32)` → `0.0` (freezing point, Req 1.3)
- `fahrenheit_to_celsius(212)` → `100.0` (boiling point, Req 1.4)
- `fahrenheit_to_celsius(-40)` → `-40.0` (intersection, Req 1.5)
- CLI with `-f 32` prints `32°F = 0.0°C` (Req 2.2)
- CLI with `-f` and no value exits 1 (Req 2.4)
- CLI with `-f abc` exits 1 and writes to stderr (Req 3.1)
- CLI with `-f -500` exits 1 and mentions absolute zero (Req 3.3)
- CLI without flag still works as before (Req 4.1)

### Property-based tests (Hypothesis, added to `test_converter.py`)

Each property test runs a minimum of **100 iterations**. The library already in use is [Hypothesis](https://hypothesis.readthedocs.io/).

Each test is tagged with a comment in the format:
`# Feature: bidirectional-temperature-conversion, Property N: <property_text>`

| Property | Test description | Strategy |
|---|---|---|
| P1 | Formula correctness | `st.floats(min_value=-459.67, max_value=1.8e6)` |
| P2 | Output format | `st.floats(min_value=-459.67, max_value=1.8e6)` + capsys |
| P3 | Backward compat | `st.floats(min_value=-273.15, max_value=1e6)` (existing test already covers this) |
| P4 | Non-numeric rejected | `st.text().filter(not is_valid_float)` |
| P5 | Below abs-zero rejected | `st.floats(max_value=-459.68)` |
| P6 | Round-trip accuracy | `st.floats(min_value=-459.67, max_value=1.8e6)` |

P3 is already covered by the existing `test_formula_and_rounding` / `test_round_trip` tests; no duplicate test is needed.
