# Requirements Document

## Introduction

This feature extends the existing `converter.py` CLI script to support bidirectional temperature conversion. By default the script converts Celsius to Fahrenheit (C→F). When the user passes a `--fahrenheit` (or `-f`) flag, the script treats the input as Fahrenheit and converts it to Celsius (F→C) instead. All existing C→F behaviour is preserved unchanged.

## Glossary

- **Converter**: The `converter.py` Python script responsible for performing temperature conversion.
- **Celsius**: A temperature scale where water freezes at 0° and boils at 100°.
- **Fahrenheit**: A temperature scale where water freezes at 32° and boils at 212°.
- **Input_Value**: The numeric temperature value provided by the user on the command line.
- **Output_Value**: The computed temperature value after conversion, rounded to two decimal places.
- **Direction_Flag**: The optional CLI flag (`--fahrenheit` / `-f`) that switches conversion direction to F→C.
- **Absolute_Zero_F**: The Fahrenheit equivalent of absolute zero: `-459.67°F`.

## Requirements

### Requirement 1: Fahrenheit-to-Celsius Conversion

**User Story:** As a user, I want to convert a Fahrenheit temperature to Celsius, so that I can work with the Celsius scale when my input is already in Fahrenheit.

#### Acceptance Criteria

1. WHEN the Direction_Flag is provided and a numeric Input_Value in Fahrenheit is given, THE Converter SHALL compute the Output_Value in Celsius using the formula `C = (F − 32) × 5/9`.
2. THE Converter SHALL return the Output_Value rounded to two decimal places.
3. WHEN the Direction_Flag is provided and the Input_Value is `32`, THE Converter SHALL return `0.00` as the Output_Value.
4. WHEN the Direction_Flag is provided and the Input_Value is `212`, THE Converter SHALL return `100.00` as the Output_Value.
5. WHEN the Direction_Flag is provided and the Input_Value is `-40`, THE Converter SHALL return `-40.00` as the Output_Value (the point where both scales intersect).

### Requirement 2: Direction Flag CLI Interface

**User Story:** As a user, I want to pass a `--fahrenheit` or `-f` flag to the script, so that I can indicate my input is in Fahrenheit without modifying any code.

#### Acceptance Criteria

1. THE Converter SHALL accept an optional Direction_Flag as either `--fahrenheit` or `-f`.
2. WHEN the Direction_Flag is provided along with a valid numeric argument, THE Converter SHALL print the Output_Value to standard output in the format: `{input}°F = {output}°C`.
3. WHEN the Direction_Flag is not provided, THE Converter SHALL behave exactly as before: accepting a Celsius input and printing in the format `{input}°C = {output}°F`.
4. WHEN the Direction_Flag is provided but no numeric argument is given, THE Converter SHALL print a usage message to standard error and exit with a non-zero exit code.

### Requirement 3: Input Validation for Fahrenheit Input

**User Story:** As a user, I want the script to validate Fahrenheit inputs the same way it validates Celsius inputs, so that I receive clear error messages for invalid values.

#### Acceptance Criteria

1. WHEN the Direction_Flag is provided and the argument is not a valid number, THE Converter SHALL print a descriptive error message to standard error and exit with a non-zero exit code.
2. WHEN the Direction_Flag is provided and more than one numeric argument is given, THE Converter SHALL print a usage message to standard error and exit with a non-zero exit code.
3. IF the Direction_Flag is provided and the Input_Value is below `Absolute_Zero_F` (`-459.67`), THEN THE Converter SHALL print an error message stating the value is below absolute zero and exit with a non-zero exit code.

### Requirement 4: Backward Compatibility

**User Story:** As an existing user, I want the default C→F behaviour to remain unchanged, so that my existing scripts and workflows are not broken.

#### Acceptance Criteria

1. WHEN the Direction_Flag is not provided, THE Converter SHALL accept a single Celsius argument and produce output identical to the pre-existing behaviour.
2. THE Converter SHALL continue to reject Celsius values below `-273.15` with the existing error message.

### Requirement 5: Round-Trip Conversion Accuracy

**User Story:** As a developer, I want both conversion directions to be mathematically consistent with each other, so that I can trust the results are correct.

#### Acceptance Criteria

1. FOR ALL valid Input_Values in Fahrenheit, converting Fahrenheit to Celsius and then back to Fahrenheit using the formula `F = (C × 9/5) + 32` SHALL produce a value within `0.01` of the original Input_Value (round-trip property).
2. THE Converter SHALL support Fahrenheit Input_Values across the full valid range from `-459.67` to `1.8e6` degrees Fahrenheit.
