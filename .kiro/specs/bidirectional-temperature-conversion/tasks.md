# Implementation Plan: Bidirectional Temperature Conversion

## Overview

Extend `converter.py` to support F→C conversion via a `--fahrenheit` / `-f` CLI flag, using `argparse` for argument parsing. Update `test_converter.py` with unit and property-based tests for the new behaviour.

## Tasks

- [x] 1. Add `fahrenheit_to_celsius` and `validate_fahrenheit_input` functions to `converter.py`
  - Implement `fahrenheit_to_celsius(fahrenheit: float) -> float` using `round((fahrenheit - 32) * 5 / 9, 2)`
  - Implement `validate_fahrenheit_input(value_str: str) -> float` mirroring `validate_input` with the `-459.67` absolute-zero bound
  - _Requirements: 1.1, 1.2, 3.1, 3.3_

  - [ ]* 1.1 Write unit tests for `fahrenheit_to_celsius`
    - Test `fahrenheit_to_celsius(32)` → `0.0` (freezing point)
    - Test `fahrenheit_to_celsius(212)` → `100.0` (boiling point)
    - Test `fahrenheit_to_celsius(-40)` → `-40.0` (intersection)
    - _Requirements: 1.3, 1.4, 1.5_

  - [ ]* 1.2 Write property test for formula correctness
    - **Property 1: F→C formula and rounding correctness**
    - **Validates: Requirements 1.1, 1.2**
    - Use `st.floats(min_value=-459.67, max_value=1.8e6)` strategy
    - Assert `fahrenheit_to_celsius(f) == round((f - 32) * 5 / 9, 2)` for all sampled values

- [x] 2. Update `main` to use `argparse` and route to the correct conversion
  - Replace manual `sys.argv` slicing with an `argparse` parser
  - Add optional `-f` / `--fahrenheit` flag
  - Route to `validate_fahrenheit_input` + `fahrenheit_to_celsius` when flag is present
  - Keep existing `validate_input` + `celsius_to_fahrenheit` path unchanged when flag is absent
  - Print `{input}°F = {output}°C` for F→C and `{input}°C = {output}°F` for C→F
  - _Requirements: 2.1, 2.2, 2.3, 2.4, 4.1, 4.2_

  - [ ]* 2.1 Write unit tests for CLI routing
    - Test `-f 32` prints `32°F = 0.0°C`
    - Test `-f` with no value exits non-zero
    - Test without flag still produces C→F output (backward compat)
    - _Requirements: 2.2, 2.3, 2.4, 4.1_

  - [ ]* 2.2 Write property test for F→C output format
    - **Property 2: F→C output format**
    - **Validates: Requirements 2.2**
    - Use `st.floats(min_value=-459.67, max_value=1.8e6)` + `capsys`
    - Assert stdout matches `{input}°F = {output}°C` pattern

  - [ ]* 2.3 Write property test for C→F backward compatibility
    - **Property 3: C→F backward compatibility invariant**
    - **Validates: Requirements 2.3, 4.1**
    - Use `st.floats(min_value=-273.15, max_value=1e6)` strategy
    - Assert output format and value are identical to pre-existing behaviour

- [x] 3. Checkpoint — Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [x] 4. Add error-handling tests for Fahrenheit input validation
  - [x] 4.1 Write unit tests for invalid Fahrenheit inputs
    - Test `-f abc` exits non-zero and writes to stderr
    - Test `-f -500` exits non-zero and mentions absolute zero
    - _Requirements: 3.1, 3.3_

  - [ ]* 4.2 Write property test for non-numeric Fahrenheit rejection
    - **Property 4: Non-numeric Fahrenheit input is rejected**
    - **Validates: Requirements 3.1**
    - Use `st.text().filter(lambda s: not is_valid_float(s))` strategy
    - Assert exit code is non-zero and stderr is non-empty

  - [ ]* 4.3 Write property test for below-absolute-zero Fahrenheit rejection
    - **Property 5: Below-absolute-zero Fahrenheit input is rejected**
    - **Validates: Requirements 3.3**
    - Use `st.floats(max_value=-459.68)` strategy
    - Assert exit code is non-zero and error message mentions absolute zero

- [x] 5. Add round-trip accuracy property test
  - [ ]* 5.1 Write property test for F→C→F round-trip accuracy
    - **Property 6: F→C→F round-trip accuracy**
    - **Validates: Requirements 5.1, 5.2**
    - Use `st.floats(min_value=-459.67, max_value=1.8e6)` strategy
    - Assert `abs((celsius * 9/5) + 32 - f) <= 0.01` for all sampled values

- [x] 6. Final checkpoint — Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

## Notes

- Tasks marked with `*` are optional and can be skipped for a faster MVP
- Each task references specific requirements for traceability
- Property tests use Hypothesis (already present in the project)
- Tag each property test with `# Feature: bidirectional-temperature-conversion, Property N: <description>`
