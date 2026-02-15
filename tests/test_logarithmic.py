"""
Tests for logarithmic and exponential functions.

Comprehensive tests for natural logarithm, base-10 logarithm, custom base
logarithms, exponential functions, and power/square root functions.
"""

import pytest
import math
from scicalc.functions.logarithmic import (
    ln, log, log10, log2, exp, pow, sqrt
)


class TestNaturalLogarithm:
    """Tests for natural logarithm (ln)."""

    def test_ln_basic(self):
        """Test natural logarithm with basic values."""
        assert ln(1) == pytest.approx(0.0, abs=1e-10)
        assert ln(math.e) == pytest.approx(1.0, abs=1e-10)
        assert ln(math.e**2) == pytest.approx(2.0, abs=1e-10)

    def test_ln_common_values(self):
        """Test natural logarithm with common values."""
        assert ln(10) == pytest.approx(2.302585092994046, abs=1e-10)
        assert ln(2) == pytest.approx(0.6931471805599453, abs=1e-10)

    def test_ln_zero_error(self):
        """Test that ln(0) raises ValueError."""
        with pytest.raises(ValueError, match="ln\\(x\\) requires x > 0"):
            ln(0)

    def test_ln_negative_error(self):
        """Test that ln of negative numbers raises ValueError."""
        with pytest.raises(ValueError, match="ln\\(x\\) requires x > 0"):
            ln(-1)
        with pytest.raises(ValueError, match="ln\\(x\\) requires x > 0"):
            ln(-10)


class TestBase10Logarithm:
    """Tests for base-10 logarithm (log)."""

    def test_log10_basic(self):
        """Test base-10 logarithm with basic values."""
        assert log(1) == pytest.approx(0.0, abs=1e-10)
        assert log(10) == pytest.approx(1.0, abs=1e-10)
        assert log(100) == pytest.approx(2.0, abs=1e-10)
        assert log(1000) == pytest.approx(3.0, abs=1e-10)

    def test_log10_function(self):
        """Test log10 function directly."""
        assert log10(1) == pytest.approx(0.0, abs=1e-10)
        assert log10(10) == pytest.approx(1.0, abs=1e-10)
        assert log10(100) == pytest.approx(2.0, abs=1e-10)

    def test_log10_zero_error(self):
        """Test that log(0) raises ValueError."""
        with pytest.raises(ValueError, match="log\\(x\\) requires x > 0"):
            log(0)

    def test_log10_negative_error(self):
        """Test that log of negative numbers raises ValueError."""
        with pytest.raises(ValueError, match="log\\(x\\) requires x > 0"):
            log(-1)


class TestCustomBaseLogarithm:
    """Tests for custom base logarithm."""

    def test_log_custom_base_2(self):
        """Test logarithm with base 2."""
        assert log(2, 2) == pytest.approx(1.0, abs=1e-10)
        assert log(8, 2) == pytest.approx(3.0, abs=1e-10)
        assert log(1024, 2) == pytest.approx(10.0, abs=1e-10)

    def test_log_custom_base_3(self):
        """Test logarithm with base 3."""
        assert log(3, 3) == pytest.approx(1.0, abs=1e-10)
        assert log(9, 3) == pytest.approx(2.0, abs=1e-10)
        assert log(27, 3) == pytest.approx(3.0, abs=1e-10)

    def test_log2_function(self):
        """Test log2 function directly."""
        assert log2(2) == pytest.approx(1.0, abs=1e-10)
        assert log2(8) == pytest.approx(3.0, abs=1e-10)
        assert log2(1024) == pytest.approx(10.0, abs=1e-10)

    def test_log_invalid_base_zero(self):
        """Test that log with base 0 raises ValueError."""
        with pytest.raises(ValueError, match="log base must be positive"):
            log(10, 0)

    def test_log_invalid_base_negative(self):
        """Test that log with negative base raises ValueError."""
        with pytest.raises(ValueError, match="log base must be positive"):
            log(10, -2)

    def test_log_invalid_base_one(self):
        """Test that log with base 1 raises ValueError."""
        with pytest.raises(ValueError, match="log base cannot be 1"):
            log(10, 1)


class TestExponentialFunction:
    """Tests for exponential function (exp)."""

    def test_exp_basic(self):
        """Test exponential function with basic values."""
        assert exp(0) == pytest.approx(1.0, abs=1e-10)
        assert exp(1) == pytest.approx(math.e, abs=1e-10)
        assert exp(2) == pytest.approx(math.e**2, abs=1e-10)

    def test_exp_negative(self):
        """Test exponential function with negative values."""
        assert exp(-1) == pytest.approx(1/math.e, abs=1e-10)
        assert exp(-2) == pytest.approx(1/(math.e**2), abs=1e-10)

    def test_exp_large_value(self):
        """Test that very large exp values raise ValueError."""
        with pytest.raises(ValueError, match="exp.*overflow"):
            exp(1000)


class TestPowerFunction:
    """Tests for power function (pow)."""

    def test_pow_basic(self):
        """Test power function with basic values."""
        assert pow(2, 3) == pytest.approx(8.0, abs=1e-10)
        assert pow(10, 2) == pytest.approx(100.0, abs=1e-10)
        assert pow(3, 4) == pytest.approx(81.0, abs=1e-10)

    def test_pow_zero_exponent(self):
        """Test power with zero exponent."""
        assert pow(5, 0) == pytest.approx(1.0, abs=1e-10)
        assert pow(100, 0) == pytest.approx(1.0, abs=1e-10)

    def test_pow_negative_exponent(self):
        """Test power with negative exponent."""
        assert pow(2, -1) == pytest.approx(0.5, abs=1e-10)
        assert pow(10, -2) == pytest.approx(0.01, abs=1e-10)

    def test_pow_fractional_exponent(self):
        """Test power with fractional exponent."""
        assert pow(4, 0.5) == pytest.approx(2.0, abs=1e-10)
        assert pow(8, 1/3) == pytest.approx(2.0, abs=1e-10)

    def test_pow_negative_base_fractional_exponent(self):
        """Test that negative base with fractional exponent raises ValueError."""
        with pytest.raises(ValueError, match="pow.*is undefined"):
            pow(-2, 0.5)


class TestSquareRootFunction:
    """Tests for square root function (sqrt)."""

    def test_sqrt_basic(self):
        """Test square root with basic values."""
        assert sqrt(0) == pytest.approx(0.0, abs=1e-10)
        assert sqrt(1) == pytest.approx(1.0, abs=1e-10)
        assert sqrt(4) == pytest.approx(2.0, abs=1e-10)
        assert sqrt(9) == pytest.approx(3.0, abs=1e-10)
        assert sqrt(16) == pytest.approx(4.0, abs=1e-10)

    def test_sqrt_non_perfect_squares(self):
        """Test square root with non-perfect squares."""
        assert sqrt(2) == pytest.approx(1.4142135623730951, abs=1e-10)
        assert sqrt(3) == pytest.approx(1.7320508075688772, abs=1e-10)
        assert sqrt(5) == pytest.approx(2.23606797749979, abs=1e-10)

    def test_sqrt_negative_error(self):
        """Test that sqrt of negative numbers raises ValueError."""
        with pytest.raises(ValueError, match="sqrt\\(x\\) requires x >= 0"):
            sqrt(-1)
        with pytest.raises(ValueError, match="sqrt\\(x\\) requires x >= 0"):
            sqrt(-4)


class TestLogarithmicIdentities:
    """Tests for logarithmic identities to verify correctness."""

    def test_log_product_rule(self):
        """Test log(x*y) = log(x) + log(y)."""
        x, y = 2, 5
        assert log(x * y) == pytest.approx(log(x) + log(y), abs=1e-10)

    def test_log_quotient_rule(self):
        """Test log(x/y) = log(x) - log(y)."""
        x, y = 10, 2
        assert log(x / y) == pytest.approx(log(x) - log(y), abs=1e-10)

    def test_log_power_rule(self):
        """Test log(x^y) = y * log(x)."""
        x, y = 3, 4
        assert log(x ** y) == pytest.approx(y * log(x), abs=1e-10)

    def test_ln_exp_inverse(self):
        """Test that ln and exp are inverse functions."""
        x = 2.5
        assert ln(exp(x)) == pytest.approx(x, abs=1e-10)
        assert exp(ln(x)) == pytest.approx(x, abs=1e-10)

    def test_log_change_of_base(self):
        """Test change of base formula: log_b(x) = log(x) / log(b)."""
        x, base = 100, 3
        assert log(x, base) == pytest.approx(log(x) / log(base), abs=1e-10)

    def test_pow_exp_relationship(self):
        """Test that pow and exp are related."""
        x = 2.0
        # e^x = exp(x)
        # a^x = exp(x * ln(a))
        a, b = 2, 3
        assert pow(a, b) == pytest.approx(exp(b * ln(a)), abs=1e-10)

    def test_sqrt_pow_relationship(self):
        """Test that sqrt(x) = x^0.5 = pow(x, 0.5)."""
        x = 16
        assert sqrt(x) == pytest.approx(pow(x, 0.5), abs=1e-10)
