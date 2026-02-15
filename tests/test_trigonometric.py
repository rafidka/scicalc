"""
Tests for trigonometric functions.

Comprehensive tests for all trigonometric, inverse trigonometric, and
hyperbolic functions, including mode switching and edge cases.
"""

import pytest
import math
from scicalc.functions.trigonometric import (
    sin, cos, tan, asin, acos, atan, atan2,
    sinh, cosh, tanh,
    set_angle_mode, get_angle_mode
)


class TestAngleMode:
    """Tests for angle mode management."""

    def test_default_mode_is_degrees(self):
        """Test that default mode is degrees."""
        assert get_angle_mode() == 'degrees'

    def test_set_angle_mode_degrees(self):
        """Test setting angle mode to degrees."""
        set_angle_mode('degrees')
        assert get_angle_mode() == 'degrees'

    def test_set_angle_mode_radians(self):
        """Test setting angle mode to radians."""
        set_angle_mode('radians')
        assert get_angle_mode() == 'radians'
        # Reset to degrees for other tests
        set_angle_mode('degrees')

    def test_invalid_angle_mode(self):
        """Test that invalid mode raises ValueError."""
        with pytest.raises(ValueError, match="Mode must be 'degrees' or 'radians'"):
            set_angle_mode('gradians')


class TestTrigonometricFunctions:
    """Tests for basic trigonometric functions (sin, cos, tan)."""

    def setup_method(self):
        """Set up test environment."""
        set_angle_mode('degrees')

    def test_sin_degrees_basic(self):
        """Test sine with basic degree values."""
        assert sin(0) == pytest.approx(0.0, abs=1e-10)
        assert sin(30) == pytest.approx(0.5, abs=1e-10)
        assert sin(90) == pytest.approx(1.0, abs=1e-10)
        assert sin(180) == pytest.approx(0.0, abs=1e-10)
        assert sin(270) == pytest.approx(-1.0, abs=1e-10)

    def test_sin_radians(self):
        """Test sine with radian values."""
        set_angle_mode('radians')
        assert sin(0) == pytest.approx(0.0, abs=1e-10)
        assert sin(math.pi/6) == pytest.approx(0.5, abs=1e-10)
        assert sin(math.pi/2) == pytest.approx(1.0, abs=1e-10)
        assert sin(math.pi) == pytest.approx(0.0, abs=1e-10)
        set_angle_mode('degrees')

    def test_cos_degrees_basic(self):
        """Test cosine with basic degree values."""
        assert cos(0) == pytest.approx(1.0, abs=1e-10)
        assert cos(60) == pytest.approx(0.5, abs=1e-10)
        assert cos(90) == pytest.approx(0.0, abs=1e-10)
        assert cos(180) == pytest.approx(-1.0, abs=1e-10)

    def test_cos_radians(self):
        """Test cosine with radian values."""
        set_angle_mode('radians')
        assert cos(0) == pytest.approx(1.0, abs=1e-10)
        assert cos(math.pi/3) == pytest.approx(0.5, abs=1e-10)
        assert cos(math.pi/2) == pytest.approx(0.0, abs=1e-10)
        assert cos(math.pi) == pytest.approx(-1.0, abs=1e-10)
        set_angle_mode('degrees')

    def test_tan_degrees_basic(self):
        """Test tangent with basic degree values."""
        assert tan(0) == pytest.approx(0.0, abs=1e-10)
        assert tan(45) == pytest.approx(1.0, abs=1e-10)
        assert tan(180) == pytest.approx(0.0, abs=1e-10)

    def test_tan_radians(self):
        """Test tangent with radian values."""
        set_angle_mode('radians')
        assert tan(0) == pytest.approx(0.0, abs=1e-10)
        assert tan(math.pi/4) == pytest.approx(1.0, abs=1e-10)
        set_angle_mode('degrees')

    def test_tan_undefined_values(self):
        """Test that tangent raises error at undefined values."""
        with pytest.raises(ValueError, match="Tangent is undefined"):
            tan(90)
        with pytest.raises(ValueError, match="Tangent is undefined"):
            tan(270)


class TestInverseTrigonometricFunctions:
    """Tests for inverse trigonometric functions (asin, acos, atan, atan2)."""

    def setup_method(self):
        """Set up test environment."""
        set_angle_mode('degrees')

    def test_asin_degrees(self):
        """Test arcsine in degrees."""
        assert asin(0) == pytest.approx(0.0, abs=1e-10)
        assert asin(0.5) == pytest.approx(30.0, abs=1e-10)
        assert asin(1) == pytest.approx(90.0, abs=1e-10)
        assert asin(-0.5) == pytest.approx(-30.0, abs=1e-10)

    def test_asin_radians(self):
        """Test arcsine in radians."""
        set_angle_mode('radians')
        assert asin(0) == pytest.approx(0.0, abs=1e-10)
        assert asin(0.5) == pytest.approx(math.pi/6, abs=1e-10)
        assert asin(1) == pytest.approx(math.pi/2, abs=1e-10)
        set_angle_mode('degrees')

    def test_asin_domain_error(self):
        """Test asin with out-of-range values."""
        with pytest.raises(ValueError, match="asin\\(x\\) requires -1 <= x <= 1"):
            asin(1.5)
        with pytest.raises(ValueError, match="asin\\(x\\) requires -1 <= x <= 1"):
            asin(-1.5)

    def test_acos_degrees(self):
        """Test arccosine in degrees."""
        assert acos(1) == pytest.approx(0.0, abs=1e-10)
        assert acos(0.5) == pytest.approx(60.0, abs=1e-10)
        assert acos(0) == pytest.approx(90.0, abs=1e-10)
        assert acos(-1) == pytest.approx(180.0, abs=1e-10)

    def test_acos_radians(self):
        """Test arccosine in radians."""
        set_angle_mode('radians')
        assert acos(1) == pytest.approx(0.0, abs=1e-10)
        assert acos(0.5) == pytest.approx(math.pi/3, abs=1e-10)
        assert acos(0) == pytest.approx(math.pi/2, abs=1e-10)
        set_angle_mode('degrees')

    def test_acos_domain_error(self):
        """Test acos with out-of-range values."""
        with pytest.raises(ValueError, match="acos\\(x\\) requires -1 <= x <= 1"):
            acos(2)
        with pytest.raises(ValueError, match="acos\\(x\\) requires -1 <= x <= 1"):
            acos(-2)

    def test_atan_degrees(self):
        """Test arctangent in degrees."""
        assert atan(0) == pytest.approx(0.0, abs=1e-10)
        assert atan(1) == pytest.approx(45.0, abs=1e-10)
        assert atan(-1) == pytest.approx(-45.0, abs=1e-10)

    def test_atan_radians(self):
        """Test arctangent in radians."""
        set_angle_mode('radians')
        assert atan(0) == pytest.approx(0.0, abs=1e-10)
        assert atan(1) == pytest.approx(math.pi/4, abs=1e-10)
        set_angle_mode('degrees')

    def test_atan2_degrees(self):
        """Test two-argument arctangent in degrees."""
        assert atan2(1, 1) == pytest.approx(45.0, abs=1e-10)
        assert atan2(1, -1) == pytest.approx(135.0, abs=1e-10)
        assert atan2(-1, -1) == pytest.approx(-135.0, abs=1e-10)
        assert atan2(-1, 1) == pytest.approx(-45.0, abs=1e-10)
        assert atan2(0, 1) == pytest.approx(0.0, abs=1e-10)
        assert atan2(1, 0) == pytest.approx(90.0, abs=1e-10)

    def test_atan2_radians(self):
        """Test two-argument arctangent in radians."""
        set_angle_mode('radians')
        assert atan2(1, 1) == pytest.approx(math.pi/4, abs=1e-10)
        assert atan2(1, 0) == pytest.approx(math.pi/2, abs=1e-10)
        set_angle_mode('degrees')


class TestHyperbolicFunctions:
    """Tests for hyperbolic functions (sinh, cosh, tanh)."""

    def test_sinh_basic(self):
        """Test hyperbolic sine."""
        assert sinh(0) == pytest.approx(0.0, abs=1e-10)
        assert sinh(1) == pytest.approx(1.1752011936438014, abs=1e-10)
        assert sinh(-1) == pytest.approx(-1.1752011936438014, abs=1e-10)

    def test_cosh_basic(self):
        """Test hyperbolic cosine."""
        assert cosh(0) == pytest.approx(1.0, abs=1e-10)
        assert cosh(1) == pytest.approx(1.5430806348152437, abs=1e-10)
        assert cosh(-1) == pytest.approx(1.5430806348152437, abs=1e-10)

    def test_tanh_basic(self):
        """Test hyperbolic tangent."""
        assert tanh(0) == pytest.approx(0.0, abs=1e-10)
        assert tanh(1) == pytest.approx(0.7615941559557649, abs=1e-10)
        assert tanh(-1) == pytest.approx(-0.7615941559557649, abs=1e-10)

    def test_hyperbolic_identities(self):
        """Test hyperbolic identities."""
        x = 2.0
        # cosh²(x) - sinh²(x) = 1
        assert cosh(x)**2 - sinh(x)**2 == pytest.approx(1.0, abs=1e-10)
        # tanh(x) = sinh(x) / cosh(x)
        assert tanh(x) == pytest.approx(sinh(x) / cosh(x), abs=1e-10)


class TestTrigonometricIdentities:
    """Tests for trigonometric identities to verify correctness."""

    def setup_method(self):
        """Set up test environment."""
        set_angle_mode('degrees')

    def test_pythagorean_identity(self):
        """Test sin²(x) + cos²(x) = 1."""
        for angle in [0, 30, 45, 60, 90, 120, 180, 270]:
            assert sin(angle)**2 + cos(angle)**2 == pytest.approx(1.0, abs=1e-10)

    def test_inverse_functions(self):
        """Test that inverse functions are actually inverses."""
        # sin(asin(x)) = x for x in [-1, 1]
        for x in [-0.9, -0.5, 0, 0.5, 0.9]:
            assert sin(asin(x)) == pytest.approx(x, abs=1e-10)
            assert cos(acos(x)) == pytest.approx(x, abs=1e-10)

        # asin(sin(x)) = x for x in appropriate range
        for angle in [-45, -30, 0, 30, 45]:
            assert asin(sin(angle)) == pytest.approx(angle, abs=1e-10)
