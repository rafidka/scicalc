"""
Trigonometric and hyperbolic functions.

This module provides trigonometric functions (sin, cos, tan, etc.) and their
inverse functions, as well as hyperbolic functions. Supports both degree and
radian modes for user convenience.
"""

import math
from typing import Union

# Module-level state for angle mode
_angle_mode = 'radians'  # Default to radians (standard for scientific calculators)


def set_angle_mode(mode: str) -> None:
    """
    Set the angle mode for trigonometric functions.

    Args:
        mode: Either 'degrees' or 'radians'

    Raises:
        ValueError: If mode is not 'degrees' or 'radians'

    Examples:
        >>> set_angle_mode('radians')
        >>> set_angle_mode('degrees')
    """
    global _angle_mode
    if mode not in ['degrees', 'radians']:
        raise ValueError("Mode must be 'degrees' or 'radians'")
    _angle_mode = mode


def get_angle_mode() -> str:
    """
    Get the current angle mode.

    Returns:
        Current angle mode ('degrees' or 'radians')

    Examples:
        >>> get_angle_mode()
        'degrees'
    """
    return _angle_mode


def _to_radians(angle: float) -> float:
    """Convert angle to radians based on current mode."""
    if _angle_mode == 'degrees':
        return math.radians(angle)
    return angle


def _from_radians(angle: float) -> float:
    """Convert angle from radians based on current mode."""
    if _angle_mode == 'degrees':
        return math.degrees(angle)
    return angle


# Trigonometric functions

def sin(x: Union[int, float]) -> float:
    """
    Calculate the sine of x.

    Args:
        x: Angle (in current angle mode)

    Returns:
        Sine of x (between -1 and 1)

    Examples:
        >>> set_angle_mode('degrees')
        >>> sin(0)
        0.0
        >>> sin(30)
        0.5
        >>> sin(90)
        1.0
    """
    return math.sin(_to_radians(x))


def cos(x: Union[int, float]) -> float:
    """
    Calculate the cosine of x.

    Args:
        x: Angle (in current angle mode)

    Returns:
        Cosine of x (between -1 and 1)

    Examples:
        >>> set_angle_mode('degrees')
        >>> cos(0)
        1.0
        >>> cos(60)
        0.5
        >>> cos(90)
        0.0
    """
    return math.cos(_to_radians(x))


def tan(x: Union[int, float]) -> float:
    """
    Calculate the tangent of x.

    Args:
        x: Angle (in current angle mode)

    Returns:
        Tangent of x

    Raises:
        ValueError: For angles where tangent is undefined (90°, 270°, etc.)

    Examples:
        >>> set_angle_mode('degrees')
        >>> tan(0)
        0.0
        >>> tan(45)
        1.0
    """
    rad = _to_radians(x)
    result = math.tan(rad)

    # Check for near-infinite results (tan at 90°, 270°, etc.)
    if abs(result) > 1e10:
        raise ValueError(f"Tangent is undefined at {x} {_angle_mode}")

    return result


# Inverse trigonometric functions

def asin(x: Union[int, float]) -> float:
    """
    Calculate the arcsine (inverse sine) of x.

    Args:
        x: Value (must be between -1 and 1)

    Returns:
        Angle whose sine is x (in current angle mode)

    Raises:
        ValueError: If x is outside the range [-1, 1]

    Examples:
        >>> set_angle_mode('degrees')
        >>> asin(0)
        0.0
        >>> asin(0.5)
        30.0
        >>> asin(1)
        90.0
    """
    if x < -1 or x > 1:
        raise ValueError(f"asin(x) requires -1 <= x <= 1, got {x}")
    return _from_radians(math.asin(x))


def acos(x: Union[int, float]) -> float:
    """
    Calculate the arccosine (inverse cosine) of x.

    Args:
        x: Value (must be between -1 and 1)

    Returns:
        Angle whose cosine is x (in current angle mode)

    Raises:
        ValueError: If x is outside the range [-1, 1]

    Examples:
        >>> set_angle_mode('degrees')
        >>> acos(1)
        0.0
        >>> acos(0.5)
        60.0
        >>> acos(0)
        90.0
    """
    if x < -1 or x > 1:
        raise ValueError(f"acos(x) requires -1 <= x <= 1, got {x}")
    return _from_radians(math.acos(x))


def atan(x: Union[int, float]) -> float:
    """
    Calculate the arctangent (inverse tangent) of x.

    Args:
        x: Value (any real number)

    Returns:
        Angle whose tangent is x (in current angle mode)

    Examples:
        >>> set_angle_mode('degrees')
        >>> atan(0)
        0.0
        >>> atan(1)
        45.0
    """
    return _from_radians(math.atan(x))


def atan2(y: Union[int, float], x: Union[int, float]) -> float:
    """
    Calculate the arctangent of y/x, considering the quadrant.

    This is more robust than atan(y/x) because it handles the signs of both
    arguments to determine the correct quadrant and avoids division by zero.

    Args:
        y: Y-coordinate
        x: X-coordinate

    Returns:
        Angle from the positive x-axis to the point (x, y) (in current angle mode)

    Examples:
        >>> set_angle_mode('degrees')
        >>> atan2(1, 1)
        45.0
        >>> atan2(1, -1)
        135.0
        >>> atan2(-1, -1)
        -135.0
    """
    return _from_radians(math.atan2(y, x))


# Hyperbolic functions

def sinh(x: Union[int, float]) -> float:
    """
    Calculate the hyperbolic sine of x.

    Args:
        x: Value (any real number)

    Returns:
        Hyperbolic sine of x

    Examples:
        >>> sinh(0)
        0.0
        >>> sinh(1)
        1.1752011936438014
    """
    return math.sinh(x)


def cosh(x: Union[int, float]) -> float:
    """
    Calculate the hyperbolic cosine of x.

    Args:
        x: Value (any real number)

    Returns:
        Hyperbolic cosine of x (always >= 1)

    Examples:
        >>> cosh(0)
        1.0
        >>> cosh(1)
        1.5430806348152437
    """
    return math.cosh(x)


def tanh(x: Union[int, float]) -> float:
    """
    Calculate the hyperbolic tangent of x.

    Args:
        x: Value (any real number)

    Returns:
        Hyperbolic tangent of x (between -1 and 1)

    Examples:
        >>> tanh(0)
        0.0
        >>> tanh(1)
        0.7615941559557649
    """
    return math.tanh(x)


# Export all public functions
__all__ = [
    'set_angle_mode',
    'get_angle_mode',
    'sin', 'cos', 'tan',
    'asin', 'acos', 'atan', 'atan2',
    'sinh', 'cosh', 'tanh',
]
