# Requirements Document

## Introduction

A Python script that converts temperature values from Celsius to Fahrenheit. The script accepts a Celsius value as input, applies the standard conversion formula, and returns the corresponding Fahrenheit value. It handles invalid inputs gracefully and provides clear output to the user.

## Glossary

- **Converter**: The Python script responsible for performing temperature conversion.
- **Celsius**: A temperature scale where water freezes at 0° and boils at 100°.
- **Fahrenheit**: A temperature scale where water freezes at 32° and boils at 212°.
- **Input_Value**: The numeric temperature value provided by the user in Celsius.
- **Output_Value**: The computed temperature value expressed in Fahrenheit.

## Requirements

### Requirement 1: Temperature Conversion

**User Story:** As a user, I want to convert a Celsius temperature to Fahrenheit, so that I can work with the Fahrenheit scale.

#### Acceptance Criteria

1. WHEN a numeric Input_Value in Celsius is provided, THE Converter SHALL compute the Output_Value in Fahrenheit using the formula `F = (C × 9/5) + 32`.
2. THE Converter SHALL return the Output_Value rounded to two decimal places.
3. WHEN the Input_Value is `0`, THE Converter SHALL return `32.00` as the Output_Value.
4. WHEN the Input_Value is `100`, THE Converter SHALL return `212.00` as the Output_Value.
5. WHEN the Input_Value is `-40`, THE Converter SHALL return `-40.00` as the Output_Value (the point where both scales intersect).

### Requirement 2: Command-Line Interface

**User Story:** As a user, I want to run the script from the command line with a Celsius value as an argument, so that I can quickly get conversions without modifying code.

#### Acceptance Criteria

1. THE Converter SHALL accept a single command-line argument representing the Input_Value in Celsius.
2. WHEN the script is executed with a valid numeric argument, THE Converter SHALL print the Output_Value to standard output in the format: `{input}°C = {output}°F`.
3. WHEN no argument is provided, THE Converter SHALL print a usage message to standard error and exit with a non-zero exit code.

### Requirement 3: Input Validation

**User Story:** As a user, I want the script to handle invalid inputs gracefully, so that I receive a clear error message instead of a crash.

#### Acceptance Criteria

1. WHEN the provided argument is not a valid number, THE Converter SHALL print a descriptive error message to standard error and exit with a non-zero exit code.
2. WHEN more than one argument is provided, THE Converter SHALL print a usage message to standard error and exit with a non-zero exit code.
3. IF the Input_Value is below `-273.15` (absolute zero in Celsius), THEN THE Converter SHALL print an error message stating the value is below absolute zero and exit with a non-zero exit code.

### Requirement 4: Conversion Accuracy (Round-Trip Property)

**User Story:** As a developer, I want the conversion to be mathematically reversible, so that I can trust the output is correct.

#### Acceptance Criteria

1. FOR ALL valid Input_Values, converting Celsius to Fahrenheit and then back to Celsius SHALL produce a value within `0.01` of the original Input_Value (round-trip property).
2. THE Converter SHALL support Input_Values across the full valid range from `-273.15` to `1.0e6` degrees Celsius.
