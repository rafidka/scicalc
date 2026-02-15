"""
Logarithmic and exponential functions.

This module provides logarithmic functions (natural log, base-10 log, and custom
base logarithms) and exponential functions. Includes appropriate error handling
for domain restrictions.
"""

import math
from typing import Union, Optional


def ln(x: Union[int, float]) -> float:
    """
    Calculate the natural logarithm (base e) of x.

    Args:
        x: Value (must be positive)

    Returns:
        Natural logarithm of x

    Raises:
        ValueError: If x is not positive

    Examples:
        >>> ln(1)
        0.0
        >>> ln(math.e)
        1.0
        >>> ln(10)
        2.302585092994046
    """
    if x <= 0:
        raise ValueError(f"ln(x) requires x > 0, got {x}")
    return math.log(x)


def log(x: Union[int, float], base: Optional[Union[int, float]] = 10) -> float:
    """
    Calculate the logarithm of x with specified base (default base-10).

    Args:
        x: Value (must be positive)
        base: Base of the logarithm (must be positive and not 1). Default is 10.

    Returns:
        Logarithm of x with the specified base

    Raises:
        ValueError: If x is not positive, or if base is not positive or equals 1

    Examples:
        >>> log(10)
        1.0
        >>> log(100)
        2.0
        >>> log(1000)
        3.0
        >>> log(8, 2)
        3.0
        >>> log(27, 3)
        3.0
    """
    if x <= 0:
        raise ValueError(f"log(x) requires x > 0, got {x}")
    if base <= 0:
        raise ValueError(f"log base must be positive, got {base}")
    if base == 1:
        raise ValueError("log base cannot be 1")

    if base == 10:
        return math.log10(x)
    else:
        # Using change of base formula: log_b(x) = ln(x) / ln(b)
        return math.log(x) / math.log(base)


def log10(x: Union[int, float]) -> float:
    """
    Calculate the base-10 logarithm of x.

    Args:
        x: Value (must be positive)

    Returns:
        Base-10 logarithm of x

    Raises:
        ValueError: If x is not positive

    Examples:
        >>> log10(10)
        1.0
        >>> log10(100)
        2.0
        >>> log10(1000)
        3.0
    """
    if x <= 0:
        raise ValueError(f"log10(x) requires x > 0, got {x}")
    return math.log10(x)


def log2(x: Union[int, float]) -> float:
    """
    Calculate the base-2 logarithm of x.

    Args:
        x: Value (must be positive)

    Returns:
        Base-2 logarithm of x

    Raises:
        ValueError: If x is not positive

    Examples:
        >>> log2(2)
        1.0
        >>> log2(8)
        3.0
        >>> log2(1024)
        10.0
    """
    if x <= 0:
        raise ValueError(f"log2(x) requires x > 0, got {x}")
    return math.log2(x)


def exp(x: Union[int, float]) -> float:
    """
    Calculate e raised to the power of x (exponential function).

    Args:
        x: Exponent (any real number)

    Returns:
        e^x

    Examples:
        >>> exp(0)
        1.0
        >>> exp(1)
        2.718281828459045
        >>> exp(2)
        7.38905609893065
    """
    try:
        return math.exp(x)
    except OverflowError:
        raise ValueError(f"exp({x}) results in overflow (value too large)")


def pow(x: Union[int, float], y: Union[int, float]) -> float:
    """
    Calculate x raised to the power of y.

    Args:
        x: Base (any real number)
        y: Exponent (any real number)

    Returns:
        x^y

    Raises:
        ValueError: If the operation is undefined (e.g., negative number to fractional power)

    Examples:
        >>> pow(2, 3)
        8.0
        >>> pow(10, 2)
        100.0
        >>> pow(2, 0.5)
        1.4142135623730951
    """
    try:
        return math.pow(x, y)
    except ValueError as e:
        raise ValueError(f"pow({x}, {y}) is undefined: {str(e)}")
    except OverflowError:
        raise ValueError(f"pow({x}, {y}) results in overflow (value too large)")


def sqrt(x: Union[int, float]) -> float:
    """
    Calculate the square root of x.

    Args:
        x: Value (must be non-negative)

    Returns:
        Square root of x

    Raises:
        ValueError: If x is negative

    Examples:
        >>> sqrt(0)
        0.0
        >>> sqrt(4)
        2.0
        >>> sqrt(2)
        1.4142135623730951
    """
    if x < 0:
        raise ValueError(f"sqrt(x) requires x >= 0, got {x}")
    return math.sqrt(x)


# Export all public functions
__all__ = [
    'ln',
    'log',
    'log10',
    'log2',
    'exp',
    'pow',
    'sqrt',
]
