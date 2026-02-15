"""
Unit tests for basic arithmetic operations.
"""

import pytest
from scicalc.evaluator import calculate


class TestBasicArithmetic:
    """Test basic arithmetic operations."""

    def test_addition_simple(self):
        assert calculate("2 + 2") == 4.0

    def test_addition_multiple(self):
        assert calculate("1 + 2 + 3 + 4") == 10.0

    def test_addition_with_negatives(self):
        assert calculate("5 + (-3)") == 2.0

    def test_subtraction_simple(self):
        assert calculate("5 - 3") == 2.0

    def test_subtraction_negative_result(self):
        assert calculate("3 - 5") == -2.0

    def test_subtraction_chain(self):
        assert calculate("10 - 3 - 2 - 1") == 4.0

    def test_multiplication_simple(self):
        assert calculate("3 * 4") == 12.0

    def test_multiplication_by_zero(self):
        assert calculate("5 * 0") == 0.0

    def test_multiplication_negative(self):
        assert calculate("-3 * 4") == -12.0

    def test_division_simple(self):
        assert calculate("10 / 2") == 5.0

    def test_division_float_result(self):
        assert calculate("7 / 2") == 3.5

    def test_division_by_one(self):
        assert calculate("42 / 1") == 42.0

    def test_power_simple(self):
        assert calculate("2 ** 3") == 8.0

    def test_power_square(self):
        assert calculate("5 ** 2") == 25.0

    def test_power_cube(self):
        assert calculate("3 ** 3") == 27.0

    def test_power_zero(self):
        assert calculate("5 ** 0") == 1.0

    def test_power_one(self):
        assert calculate("5 ** 1") == 5.0

    def test_power_negative_exponent(self):
        assert calculate("2 ** -3") == 0.125

    def test_power_fractional(self):
        result = calculate("4 ** 0.5")
        assert abs(result - 2.0) < 1e-10

    def test_modulo_simple(self):
        assert calculate("10 % 3") == 1.0

    def test_modulo_exact_division(self):
        assert calculate("10 % 5") == 0.0

    def test_modulo_larger_divisor(self):
        assert calculate("3 % 5") == 3.0


class TestPEMDAS:
    """Test order of operations (PEMDAS/BODMAS)."""

    def test_multiplication_before_addition(self):
        assert calculate("2 + 3 * 4") == 14.0  # Not 20

    def test_division_before_subtraction(self):
        assert calculate("10 - 8 / 2") == 6.0  # Not 1

    def test_power_before_multiplication(self):
        assert calculate("2 * 3 ** 2") == 18.0  # Not 36

    def test_left_to_right_same_precedence(self):
        assert calculate("10 / 2 * 3") == 15.0  # (10 / 2) * 3

    def test_parentheses_override(self):
        assert calculate("(2 + 3) * 4") == 20.0

    def test_nested_parentheses(self):
        assert calculate("((1 + 2) * 3) + 4") == 13.0

    def test_complex_expression(self):
        result = calculate("2 + 3 * 4 ** 2 - 10 / 5")
        expected = 2 + 3 * 16 - 2
        assert result == expected


class TestEdgeCases:
    """Test edge cases in arithmetic."""

    def test_zero_operations(self):
        assert calculate("0 + 0") == 0.0
        assert calculate("0 - 0") == 0.0
        assert calculate("0 * 5") == 0.0

    def test_identity_operations(self):
        assert calculate("5 + 0") == 5.0
        assert calculate("5 - 0") == 5.0
        assert calculate("5 * 1") == 5.0
        assert calculate("5 / 1") == 5.0

    def test_negative_numbers(self):
        assert calculate("-5 + 3") == -2.0
        assert calculate("-5 - 3") == -8.0
        assert calculate("-5 * -3") == 15.0

    def test_decimal_precision(self):
        result = calculate("0.1 + 0.1 + 0.1")
        assert abs(result - 0.3) < 1e-10

    def test_large_numbers(self):
        result = calculate("1000000 * 1000000")
        assert result == 1e12

    def test_very_small_numbers(self):
        result = calculate("0.000001 * 0.000001")
        assert abs(result - 1e-12) < 1e-20


class TestParentheses:
    """Test parentheses handling."""

    def test_simple_parentheses(self):
        assert calculate("(5)") == 5.0

    def test_redundant_parentheses(self):
        assert calculate("((((5))))") == 5.0

    def test_parentheses_change_order(self):
        without = calculate("2 + 3 * 4")
        with_parens = calculate("(2 + 3) * 4")
        assert without == 14.0
        assert with_parens == 20.0

    def test_multiple_parentheses_groups(self):
        assert calculate("(2 + 3) * (4 + 5)") == 45.0

    def test_nested_operations(self):
        assert calculate("2 * (3 + (4 * 5))") == 46.0


class TestUnaryOperators:
    """Test unary plus and minus."""

    def test_unary_minus_simple(self):
        assert calculate("-5") == -5.0

    def test_unary_plus_simple(self):
        assert calculate("+5") == 5.0

    def test_double_negative(self):
        assert calculate("--5") == 5.0

    def test_unary_in_expression(self):
        assert calculate("2 + -3") == -1.0

    def test_unary_with_parentheses(self):
        assert calculate("-(2 + 3)") == -5.0

    def test_multiple_unary(self):
        assert calculate("-(-(-5))") == -5.0


class TestRealWorldCalculations:
    """Test real-world calculation scenarios."""

    def test_percentage_calculation(self):
        # 15% of 200
        result = calculate("200 * 15 / 100")
        assert result == 30.0

    def test_average(self):
        # Average of 10, 20, 30
        result = calculate("(10 + 20 + 30) / 3")
        assert result == 20.0

    def test_area_of_circle(self):
        # Area = π * r^2, r = 5
        result = calculate("pi * 5 ** 2")
        import math
        assert abs(result - math.pi * 25) < 1e-10

    def test_temperature_conversion(self):
        # Celsius to Fahrenheit: F = C * 9/5 + 32
        # 100°C should be 212°F
        result = calculate("100 * 9 / 5 + 32")
        assert result == 212.0

    def test_compound_calculation(self):
        # ((2 + 3) * 4 - 10) / 2 + 5
        result = calculate("((2 + 3) * 4 - 10) / 2 + 5")
        expected = ((2 + 3) * 4 - 10) / 2 + 5
        assert result == expected
