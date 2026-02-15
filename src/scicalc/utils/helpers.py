"""
Helper utilities for the calculator.

Includes:
- Error message formatting
- Input validation
- Conversion utilities
"""


def format_result(value):
    """
    Format a numeric result for display.

    Args:
        value: Numeric or complex value to format

    Returns:
        String representation of the value
    """
    if isinstance(value, complex):
        if value.imag >= 0:
            return f"{value.real} + {value.imag}j"
        else:
            return f"{value.real} - {abs(value.imag)}j"
    return str(value)


def validate_input(expression: str) -> bool:
    """
    Validate user input for basic sanity checks.

    Args:
        expression: User input string

    Returns:
        True if input passes basic validation
    """
    if not expression or not expression.strip():
        return False
    return True
