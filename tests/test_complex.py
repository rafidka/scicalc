"""
Tests for complex number operations.

Tests all functionality in src/scicalc/functions/complex_ops.py
"""

import pytest
import math
import cmath
from scicalc.functions import complex_ops


class TestParseComplex:
    """Tests for parse_complex function."""

    def test_parse_standard_format(self):
        """Test parsing standard format like 3+4j."""
        assert complex_ops.parse_complex("3+4j") == 3 + 4j
        assert complex_ops.parse_complex("3-4j") == 3 - 4j
        assert complex_ops.parse_complex("-3+4j") == -3 + 4j
        assert complex_ops.parse_complex("-3-4j") == -3 - 4j

    def test_parse_with_i(self):
        """Test parsing with 'i' instead of 'j'."""
        assert complex_ops.parse_complex("3+4i") == 3 + 4j
        assert complex_ops.parse_complex("3-4i") == 3 - 4j

    def test_parse_with_spaces(self):
        """Test parsing with spaces."""
        assert complex_ops.parse_complex("3 + 4j") == 3 + 4j
        assert complex_ops.parse_complex("3 - 4j") == 3 - 4j
        assert complex_ops.parse_complex(" 3+4j ") == 3 + 4j

    def test_parse_real_only(self):
        """Test parsing real numbers."""
        assert complex_ops.parse_complex("5") == 5 + 0j
        assert complex_ops.parse_complex("3.14") == 3.14 + 0j
        assert complex_ops.parse_complex("-2") == -2 + 0j

    def test_parse_imaginary_only(self):
        """Test parsing purely imaginary numbers."""
        assert complex_ops.parse_complex("4j") == 4j
        assert complex_ops.parse_complex("-2j") == -2j
        assert complex_ops.parse_complex("1j") == 1j

    def test_parse_decimals(self):
        """Test parsing with decimal numbers."""
        assert complex_ops.parse_complex("3.5+4.2j") == 3.5 + 4.2j
        assert complex_ops.parse_complex("0.5-0.5j") == 0.5 - 0.5j

    def test_parse_zero(self):
        """Test parsing zero."""
        assert complex_ops.parse_complex("0") == 0 + 0j
        assert complex_ops.parse_complex("0j") == 0j

    def test_parse_invalid(self):
        """Test parsing invalid strings."""
        with pytest.raises(ValueError):
            complex_ops.parse_complex("")
        with pytest.raises(ValueError):
            complex_ops.parse_complex("abc")
        with pytest.raises(ValueError):
            complex_ops.parse_complex("3+4+5j")


class TestMagnitude:
    """Tests for magnitude function."""

    def test_pythagorean_triple(self):
        """Test with 3-4-5 Pythagorean triple."""
        assert complex_ops.magnitude(3 + 4j) == 5.0

    def test_real_number(self):
        """Test magnitude of real numbers."""
        assert complex_ops.magnitude(5 + 0j) == 5.0
        assert complex_ops.magnitude(-3 + 0j) == 3.0

    def test_imaginary_number(self):
        """Test magnitude of purely imaginary numbers."""
        assert complex_ops.magnitude(0 + 4j) == 4.0
        assert complex_ops.magnitude(0 - 4j) == 4.0

    def test_unit_circle(self):
        """Test magnitude of numbers on unit circle."""
        assert abs(complex_ops.magnitude(cmath.exp(1j * math.pi / 4)) - 1.0) < 1e-10

    def test_zero(self):
        """Test magnitude of zero."""
        assert complex_ops.magnitude(0 + 0j) == 0.0


class TestPhase:
    """Tests for phase function."""

    def test_phase_first_quadrant(self):
        """Test phase of number in first quadrant."""
        result = complex_ops.phase(1 + 1j)
        assert abs(result - math.pi / 4) < 1e-10

    def test_phase_degrees(self):
        """Test phase in degrees."""
        result = complex_ops.phase(1 + 1j, degrees=True)
        assert abs(result - 45.0) < 1e-10

    def test_phase_axes(self):
        """Test phase on coordinate axes."""
        assert complex_ops.phase(1 + 0j) == 0.0
        assert abs(complex_ops.phase(0 + 1j) - math.pi / 2) < 1e-10
        assert abs(abs(complex_ops.phase(-1 + 0j)) - math.pi) < 1e-10

    def test_phase_quadrants(self):
        """Test phase in different quadrants."""
        # First quadrant
        assert 0 < complex_ops.phase(1 + 1j) < math.pi / 2
        # Second quadrant
        assert math.pi / 2 < complex_ops.phase(-1 + 1j) < math.pi
        # Third quadrant
        assert -math.pi < complex_ops.phase(-1 - 1j) < -math.pi / 2
        # Fourth quadrant
        assert -math.pi / 2 < complex_ops.phase(1 - 1j) < 0


class TestConjugate:
    """Tests for conjugate function."""

    def test_conjugate_positive_imaginary(self):
        """Test conjugate with positive imaginary part."""
        assert complex_ops.conjugate(3 + 4j) == 3 - 4j

    def test_conjugate_negative_imaginary(self):
        """Test conjugate with negative imaginary part."""
        assert complex_ops.conjugate(2 - 5j) == 2 + 5j

    def test_conjugate_real(self):
        """Test conjugate of real number."""
        assert complex_ops.conjugate(5 + 0j) == 5 - 0j

    def test_conjugate_imaginary(self):
        """Test conjugate of purely imaginary number."""
        assert complex_ops.conjugate(0 + 3j) == 0 - 3j

    def test_conjugate_twice(self):
        """Test that conjugating twice gives original."""
        z = 3 + 4j
        assert complex_ops.conjugate(complex_ops.conjugate(z)) == z


class TestPolarConversion:
    """Tests for polar/rectangular conversion."""

    def test_to_polar_basic(self):
        """Test basic to_polar conversion."""
        r, theta = complex_ops.to_polar(3 + 4j)
        assert abs(r - 5.0) < 1e-10
        assert abs(theta - 0.9272952180016122) < 1e-10

    def test_to_polar_degrees(self):
        """Test to_polar with degrees."""
        r, theta = complex_ops.to_polar(1 + 1j, degrees=True)
        assert abs(r - math.sqrt(2)) < 1e-10
        assert abs(theta - 45.0) < 1e-10

    def test_from_polar_basic(self):
        """Test basic from_polar conversion."""
        z = complex_ops.from_polar(5.0, 0.9272952180016122)
        assert abs(z.real - 3.0) < 1e-10
        assert abs(z.imag - 4.0) < 1e-10

    def test_from_polar_degrees(self):
        """Test from_polar with degrees."""
        z = complex_ops.from_polar(math.sqrt(2), 45, degrees=True)
        assert abs(z.real - 1.0) < 1e-3
        assert abs(z.imag - 1.0) < 1e-3

    def test_round_trip(self):
        """Test converting to polar and back."""
        original = 3 + 4j
        r, theta = complex_ops.to_polar(original)
        result = complex_ops.from_polar(r, theta)
        assert abs(result.real - original.real) < 1e-10
        assert abs(result.imag - original.imag) < 1e-10


class TestArithmetic:
    """Tests for complex arithmetic operations."""

    def test_addition(self):
        """Test complex addition."""
        assert complex_ops.add(3 + 4j, 1 + 2j) == 4 + 6j
        assert complex_ops.add(3 + 4j, 5) == 8 + 4j

    def test_subtraction(self):
        """Test complex subtraction."""
        assert complex_ops.subtract(5 + 7j, 2 + 3j) == 3 + 4j
        assert complex_ops.subtract(5 + 3j, 2) == 3 + 3j

    def test_multiplication(self):
        """Test complex multiplication."""
        assert complex_ops.multiply(2 + 3j, 4 + 5j) == -7 + 22j
        assert complex_ops.multiply(3 + 4j, 2) == 6 + 8j

    def test_division(self):
        """Test complex division."""
        result = complex_ops.divide(1 + 2j, 3 + 4j)
        assert abs(result - (0.44 + 0.08j)) < 1e-10

    def test_division_by_zero(self):
        """Test division by zero raises error."""
        with pytest.raises(ZeroDivisionError):
            complex_ops.divide(1 + 2j, 0 + 0j)

    def test_power(self):
        """Test raising to a power."""
        assert complex_ops.power(2 + 3j, 2) == -5 + 12j
        result = complex_ops.power(1 + 1j, 3)
        assert abs(result - (-2 + 2j)) < 1e-10

    def test_sqrt(self):
        """Test square root."""
        assert complex_ops.sqrt(-1 + 0j) == 1j
        result = complex_ops.sqrt(3 + 4j)
        assert abs(result - (2 + 1j)) < 1e-10


class TestTranscendental:
    """Tests for transcendental functions."""

    def test_exp(self):
        """Test exponential function."""
        result = complex_ops.exp(0 + 0j)
        assert abs(result - 1.0) < 1e-10

        # Euler's formula: e^(i*pi) = -1
        result = complex_ops.exp(1j * math.pi)
        assert abs(result - (-1 + 0j)) < 1e-10

    def test_log(self):
        """Test natural logarithm."""
        result = complex_ops.log(cmath.e + 0j)
        assert abs(result - (1 + 0j)) < 1e-10

        result = complex_ops.log(1 + 0j)
        assert abs(result) < 1e-10

    def test_log_with_base(self):
        """Test logarithm with custom base."""
        result = complex_ops.log(100 + 0j, 10)
        assert abs(result - (2 + 0j)) < 1e-10

    def test_sin(self):
        """Test sine function."""
        result = complex_ops.sin(0 + 0j)
        assert abs(result) < 1e-10

        result = complex_ops.sin(math.pi / 2 + 0j)
        assert abs(result - (1 + 0j)) < 1e-10

    def test_cos(self):
        """Test cosine function."""
        result = complex_ops.cos(0 + 0j)
        assert abs(result - (1 + 0j)) < 1e-10

        result = complex_ops.cos(math.pi + 0j)
        assert abs(result - (-1 + 0j)) < 1e-10

    def test_tan(self):
        """Test tangent function."""
        result = complex_ops.tan(0 + 0j)
        assert abs(result) < 1e-10

    def test_sinh(self):
        """Test hyperbolic sine."""
        result = complex_ops.sinh(0 + 0j)
        assert abs(result) < 1e-10

    def test_cosh(self):
        """Test hyperbolic cosine."""
        result = complex_ops.cosh(0 + 0j)
        assert abs(result - (1 + 0j)) < 1e-10

    def test_tanh(self):
        """Test hyperbolic tangent."""
        result = complex_ops.tanh(0 + 0j)
        assert abs(result) < 1e-10


class TestEdgeCases:
    """Test edge cases and special values."""

    def test_very_large_numbers(self):
        """Test with very large numbers."""
        z = complex_ops.parse_complex("1e10+1e10j")
        assert complex_ops.magnitude(z) > 1e10

    def test_very_small_numbers(self):
        """Test with very small numbers."""
        z = complex_ops.parse_complex("1e-10+1e-10j")
        assert complex_ops.magnitude(z) < 1e-9

    def test_negative_zero(self):
        """Test handling of negative zero."""
        z1 = complex(0.0, -0.0)
        z2 = complex(0.0, 0.0)
        assert complex_ops.magnitude(z1) == complex_ops.magnitude(z2)
