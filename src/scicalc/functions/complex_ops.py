"""
Complex number operations.

This module provides comprehensive support for complex numbers including:
- Complex number parsing (a + bj format)
- Complex arithmetic operations
- Magnitude (abs), phase, conjugate
- Polar/rectangular conversion
"""

import re
import cmath
import math
from typing import Union, Tuple


def parse_complex(s: str) -> complex:
    """
    Parse a string into a complex number.

    Supports formats:
    - "3+4j" or "3+4i"
    - "3-4j" or "3-4i"
    - "3" (real only)
    - "4j" or "4i" (imaginary only)
    - "3 + 4j" (with spaces)

    Args:
        s: String representation of a complex number

    Returns:
        Complex number

    Raises:
        ValueError: If the string cannot be parsed as a complex number

    Examples:
        >>> parse_complex("3+4j")
        (3+4j)
        >>> parse_complex("3-4i")
        (3-4j)
        >>> parse_complex("5")
        (5+0j)
        >>> parse_complex("2j")
        2j
    """
    # Remove all whitespace
    s = s.strip().replace(" ", "")

    # Replace 'i' with 'j' for Python compatibility
    s = s.replace('i', 'j')

    # Handle empty string
    if not s:
        raise ValueError("Cannot parse empty string as complex number")

    try:
        # Python's complex() can handle most formats
        return complex(s)
    except ValueError:
        # Try manual parsing for edge cases
        # Pattern: optional sign, number, optional sign, number, j
        pattern = r'^([+-]?\d+\.?\d*)?([+-]\d+\.?\d*)?j?$'
        match = re.match(pattern, s)

        if match:
            real_str = match.group(1) or '0'
            imag_str = match.group(2) or '0'

            real = float(real_str) if real_str else 0.0
            imag = float(imag_str) if imag_str else 0.0

            return complex(real, imag)

        raise ValueError(f"Cannot parse '{s}' as a complex number")


def magnitude(z: complex) -> float:
    """
    Calculate the magnitude (absolute value) of a complex number.

    Args:
        z: Complex number

    Returns:
        Magnitude of the complex number

    Examples:
        >>> magnitude(3+4j)
        5.0
        >>> magnitude(1+0j)
        1.0
    """
    return abs(z)


def phase(z: complex, degrees: bool = False) -> float:
    """
    Calculate the phase (argument) of a complex number.

    Args:
        z: Complex number
        degrees: If True, return result in degrees; otherwise radians

    Returns:
        Phase angle of the complex number

    Examples:
        >>> phase(1+1j)
        0.7853981633974483
        >>> phase(1+1j, degrees=True)
        45.0
    """
    result = cmath.phase(z)

    if degrees:
        result = math.degrees(result)

    return result


def conjugate(z: complex) -> complex:
    """
    Calculate the complex conjugate.

    Args:
        z: Complex number

    Returns:
        Complex conjugate of z

    Examples:
        >>> conjugate(3+4j)
        (3-4j)
        >>> conjugate(2-5j)
        (2+5j)
    """
    return z.conjugate()


def to_polar(z: complex, degrees: bool = False) -> Tuple[float, float]:
    """
    Convert a complex number from rectangular to polar form.

    Args:
        z: Complex number in rectangular form (a + bj)
        degrees: If True, return angle in degrees; otherwise radians

    Returns:
        Tuple of (magnitude, phase) in polar form

    Examples:
        >>> to_polar(3+4j)
        (5.0, 0.9272952180016122)
        >>> to_polar(1+1j, degrees=True)
        (1.4142135623730951, 45.0)
    """
    r = magnitude(z)
    theta = phase(z, degrees=degrees)
    return (r, theta)


def from_polar(r: float, theta: float, degrees: bool = False) -> complex:
    """
    Convert a complex number from polar to rectangular form.

    Args:
        r: Magnitude
        theta: Phase angle
        degrees: If True, theta is in degrees; otherwise radians

    Returns:
        Complex number in rectangular form (a + bj)

    Examples:
        >>> from_polar(5.0, 0.9272952180016122)
        (3+4j)
        >>> from_polar(1.414, 45, degrees=True)
        (0.9997+0.9997j)
    """
    if degrees:
        theta = math.radians(theta)

    return cmath.rect(r, theta)


def add(z1: complex, z2: complex) -> complex:
    """
    Add two complex numbers.

    Args:
        z1: First complex number
        z2: Second complex number

    Returns:
        Sum of z1 and z2
    """
    return z1 + z2


def subtract(z1: complex, z2: complex) -> complex:
    """
    Subtract two complex numbers.

    Args:
        z1: First complex number
        z2: Second complex number

    Returns:
        Difference of z1 and z2
    """
    return z1 - z2


def multiply(z1: complex, z2: complex) -> complex:
    """
    Multiply two complex numbers.

    Args:
        z1: First complex number
        z2: Second complex number

    Returns:
        Product of z1 and z2
    """
    return z1 * z2


def divide(z1: complex, z2: complex) -> complex:
    """
    Divide two complex numbers.

    Args:
        z1: Numerator
        z2: Denominator

    Returns:
        Quotient of z1 / z2

    Raises:
        ZeroDivisionError: If z2 is zero
    """
    if z2 == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return z1 / z2


def power(z: complex, n: Union[int, float, complex]) -> complex:
    """
    Raise a complex number to a power.

    Args:
        z: Base complex number
        n: Exponent (can be int, float, or complex)

    Returns:
        z raised to the power of n

    Examples:
        >>> power(2+3j, 2)
        (-5+12j)
    """
    return z ** n


def sqrt(z: complex) -> complex:
    """
    Calculate the square root of a complex number.

    Args:
        z: Complex number

    Returns:
        Square root of z

    Examples:
        >>> sqrt(-1+0j)
        1j
        >>> sqrt(3+4j)
        (2+1j)
    """
    return cmath.sqrt(z)


def exp(z: complex) -> complex:
    """
    Calculate e raised to the power of a complex number.

    Args:
        z: Complex number

    Returns:
        e^z
    """
    return cmath.exp(z)


def log(z: complex, base: Union[float, complex, None] = None) -> complex:
    """
    Calculate the natural logarithm of a complex number.

    Args:
        z: Complex number
        base: Optional base for the logarithm (default is natural log)

    Returns:
        Logarithm of z

    Examples:
        >>> log(cmath.e)
        (1+0j)
    """
    if base is None:
        return cmath.log(z)
    return cmath.log(z) / cmath.log(base)


def sin(z: complex) -> complex:
    """Calculate sine of a complex number."""
    return cmath.sin(z)


def cos(z: complex) -> complex:
    """Calculate cosine of a complex number."""
    return cmath.cos(z)


def tan(z: complex) -> complex:
    """Calculate tangent of a complex number."""
    return cmath.tan(z)


def sinh(z: complex) -> complex:
    """Calculate hyperbolic sine of a complex number."""
    return cmath.sinh(z)


def cosh(z: complex) -> complex:
    """Calculate hyperbolic cosine of a complex number."""
    return cmath.cosh(z)


def tanh(z: complex) -> complex:
    """Calculate hyperbolic tangent of a complex number."""
    return cmath.tanh(z)


# Export all functions
__all__ = [
    'parse_complex',
    'magnitude',
    'phase',
    'conjugate',
    'to_polar',
    'from_polar',
    'add',
    'subtract',
    'multiply',
    'divide',
    'power',
    'sqrt',
    'exp',
    'log',
    'sin',
    'cos',
    'tan',
    'sinh',
    'cosh',
    'tanh',
]
