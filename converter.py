import sys


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit, rounded to 2 decimal places."""
    return round((celsius * 9 / 5) + 32, 2)


def validate_input(args: list[str]) -> float:
    """Validate CLI arguments and return the parsed Celsius value."""
    if len(args) != 1:
        raise ValueError(f"Usage: python converter.py <celsius>")

    try:
        value = float(args[0])
    except ValueError:
        raise ValueError(f"Error: invalid value '{args[0]}', expected a number")

    if value < -273.15:
        raise ValueError(f"Error: {args[0]} is below absolute zero (-273.15°C)")

    return value


def main() -> None:
    try:
        celsius = validate_input(sys.argv[1:])
        fahrenheit = celsius_to_fahrenheit(celsius)
        print(f"{sys.argv[1]}°C = {fahrenheit}°F")
    except ValueError as e:
        print(e, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
