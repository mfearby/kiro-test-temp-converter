# Implementation Plan: Celsius to Fahrenheit Converter

## Overview

Implement a single-file Python CLI script (`converter.py`) with a pure conversion function, input validation, and a CLI entry point. Tests use `pytest` and `hypothesis`.

## Tasks

- [x] 1. Create `converter.py` with the core conversion function and validation layer
  - Implement `celsius_to_fahrenheit(celsius: float) -> float` using `round((celsius * 9 / 5) + 32, 2)`
  - Implement `validate_input(args: list[str]) -> float` checking argument count, numeric type, and `>= -273.15`
  - Implement `main()` entry point wiring validation → conversion → stdout output in format `{input}°C = {output}°F`
  - Handle all errors by writing to `stderr` and exiting with code `1`
  - _Requirements: 1.1, 1.2, 2.1, 2.2, 2.3, 3.1, 3.2, 3.3_

- [x] 2. Write unit tests in `test_converter.py`
  - [x] 2.1 Write unit tests for `celsius_to_fahrenheit`
    - `celsius_to_fahrenheit(0)` → `32.0` (Requirement 1.3)
    - `celsius_to_fahrenheit(100)` → `212.0` (Requirement 1.4)
    - `celsius_to_fahrenheit(-40)` → `-40.0` (Requirement 1.5)
    - _Requirements: 1.3, 1.4, 1.5_

  - [x] 2.2 Write unit tests for CLI error paths
    - No args → exits 1, message on stderr (Requirement 2.3)
    - Two args → exits 1 (Requirement 3.2)
    - Non-numeric arg `"abc"` → exits 1, message on stderr (Requirement 3.1)
    - Value `-300` → exits 1, absolute-zero message on stderr (Requirement 3.3)
    - _Requirements: 2.3, 3.1, 3.2, 3.3_

  - [x] 2.3 Write unit test for output format
    - Capture stdout for a valid input and assert it matches `{input}°C = {output}°F`
    - _Requirements: 2.2_

- [ ] 3. Write property-based tests using Hypothesis
  - [ ]* 3.1 Write property test for formula and rounding correctness
    - **Property 1: Formula and rounding correctness**
    - **Validates: Requirements 1.1, 1.2**
    - Use `@given(st.floats(min_value=-273.15, max_value=1e6, allow_nan=False, allow_infinity=False))`

  - [ ]* 3.2 Write property test for non-numeric input rejection
    - **Property 3: Non-numeric input is rejected**
    - **Validates: Requirements 3.1**
    - Use `@given(st.text().filter(lambda s: not is_valid_float(s)))`

  - [ ]* 3.3 Write property test for wrong argument count rejection
    - **Property 4: Too many arguments are rejected**
    - **Validates: Requirements 2.3, 3.2**
    - Use `@given(st.lists(st.text(), min_size=2))`

  - [ ]* 3.4 Write property test for below-absolute-zero rejection
    - **Property 5: Below-absolute-zero input is rejected**
    - **Validates: Requirements 3.3**
    - Use `@given(st.floats(max_value=-273.16, allow_nan=False, allow_infinity=False))`

  - [ ]* 3.5 Write property test for Celsius → Fahrenheit → Celsius round-trip
    - **Property 6: Round-trip consistency**
    - **Validates: Requirements 4.1, 4.2**
    - Use `@given(st.floats(min_value=-273.15, max_value=1e6, allow_nan=False, allow_infinity=False))`
    - Assert `abs((fahrenheit - 32) * 5 / 9 - celsius) <= 0.01`

- [ ] 4. Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

## Notes

- Tasks marked with `*` are optional and can be skipped for a faster MVP
- Each task references specific requirements for traceability
- Install dependencies with `pip install pytest hypothesis` before running tests
- Run tests with `pytest test_converter.py`
