import argparse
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


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius, rounded to 2 decimal places."""
    return round((fahrenheit - 32) * 5 / 9, 2)


def validate_fahrenheit_input(value_str: str) -> float:
    """Parse and validate a Fahrenheit value string."""
    try:
        value = float(value_str)
    except ValueError:
        raise ValueError(f"Error: invalid value '{value_str}', expected a number")
    if value < -459.67:
        raise ValueError(f"Error: {value_str} is below absolute zero (-459.67°F)")
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description="Temperature converter")
    parser.add_argument("temperature", help="Temperature value to convert")
    parser.add_argument("-f", "--fahrenheit", action="store_true",
                        help="Convert Fahrenheit to Celsius (default: Celsius to Fahrenheit)")
    args = parser.parse_args()

    try:
        if args.fahrenheit:
            value = validate_fahrenheit_input(args.temperature)
            result = fahrenheit_to_celsius(value)
            print(f"{args.temperature}°F = {result}°C")
        else:
            celsius = validate_input([args.temperature])
            fahrenheit = celsius_to_fahrenheit(celsius)
            print(f"{args.temperature}°C = {fahrenheit}°F")
    except ValueError as e:
        print(e, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
