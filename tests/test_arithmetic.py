"""
Unit tests for basic arithmetic operations.
"""

import pytest
import math
from scicalc.evaluator import calculate, Evaluator


class TestBasicArithmetic:
    """Test basic arithmetic operations."""

    def test_addition_simple(self):
        assert calculate("2 + 2") == 4.0

    def test_addition_multiple(self):
        assert calculate("1 + 2 + 3 + 4") == 10.0

    def test_subtraction_simple(self):
        assert calculate("5 - 3") == 2.0

    def test_subtraction_negative_result(self):
        assert calculate("3 - 5") == -2.0

    def test_multiplication_simple(self):
        assert calculate("3 * 4") == 12.0

    def test_multiplication_by_zero(self):
        assert calculate("5 * 0") == 0.0

    def test_division_simple(self):
        assert calculate("10 / 2") == 5.0

    def test_division_float_result(self):
        assert calculate("7 / 2") == 3.5

    def test_power_simple(self):
        assert calculate("2 ** 3") == 8.0

    def test_power_square(self):
        assert calculate("5 ** 2") == 25.0

    def test_modulo_simple(self):
        assert calculate("10 % 3") == 1.0


class TestOperatorPrecedence:
    """Test order of operations (PEMDAS/BODMAS)."""

    def test_multiplication_before_addition(self):
        assert calculate("2 + 3 * 4") == 14.0

    def test_division_before_subtraction(self):
        assert calculate("10 - 8 / 2") == 6.0

    def test_power_before_multiplication(self):
        assert calculate("2 * 3 ** 2") == 18.0

    def test_parentheses_override(self):
        assert calculate("(2 + 3) * 4") == 20.0

    def test_nested_parentheses(self):
        assert calculate("((1 + 2) * 3) + 4") == 13.0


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


class TestConstants:
    """Test mathematical constants."""

    def test_pi_constant(self):
        result = calculate("pi")
        assert abs(result - math.pi) < 1e-10

    def test_e_constant(self):
        result = calculate("e")
        assert abs(result - math.e) < 1e-10

    def test_tau_constant(self):
        result = calculate("tau")
        assert abs(result - math.tau) < 1e-10


class TestVariables:
    """Test variable storage and ans."""

    def test_ans_variable(self):
        evaluator = Evaluator()
        calculate("5 + 3", evaluator)
        result = calculate("ans * 2", evaluator)
        assert result == 16.0

    def test_custom_variable(self):
        evaluator = Evaluator()
        evaluator.set_variable("x", 10.0)
        result = calculate("x + 5", evaluator)
        assert result == 15.0


class TestFunctions:
    """Test mathematical functions."""

    def test_abs_positive(self):
        assert calculate("abs(5)") == 5.0

    def test_abs_negative(self):
        assert calculate("abs(-5)") == 5.0

    def test_sqrt(self):
        assert calculate("sqrt(16)") == 4.0

    def test_min(self):
        assert calculate("min(3, 1, 4)") == 1.0

    def test_max(self):
        assert calculate("max(3, 1, 4)") == 4.0


class TestErrorHandling:
    """Test error conditions."""

    def test_division_by_zero(self):
        with pytest.raises(ValueError, match="Division by zero"):
            calculate("5 / 0")

    def test_modulo_by_zero(self):
        with pytest.raises(ValueError, match="Modulo by zero"):
            calculate("5 % 0")

    def test_undefined_variable(self):
        with pytest.raises(ValueError, match="Undefined variable"):
            calculate("unknown_var")

    def test_unknown_function(self):
        with pytest.raises(ValueError, match="Unknown function"):
            calculate("unknown_func(5)")
