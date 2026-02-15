"""
Unit tests for the evaluator module.
"""

import pytest
import math
from scicalc.evaluator import Evaluator, calculate
from scicalc.parser import Parser


class TestEvaluator:
    """Test the evaluator."""

    def test_number(self):
        result = calculate("42")
        assert result == 42.0

    def test_addition(self):
        result = calculate("2 + 3")
        assert result == 5.0

    def test_subtraction(self):
        result = calculate("5 - 3")
        assert result == 2.0

    def test_multiplication(self):
        result = calculate("4 * 5")
        assert result == 20.0

    def test_division(self):
        result = calculate("10 / 2")
        assert result == 5.0

    def test_power(self):
        result = calculate("2 ** 3")
        assert result == 8.0

    def test_modulo(self):
        result = calculate("10 % 3")
        assert result == 1.0

    def test_operator_precedence(self):
        result = calculate("2 + 3 * 4")
        assert result == 14.0  # 2 + (3 * 4)

    def test_parentheses(self):
        result = calculate("(2 + 3) * 4")
        assert result == 20.0

    def test_nested_parentheses(self):
        result = calculate("((2 + 3) * 4) - 1")
        assert result == 19.0

    def test_unary_minus(self):
        result = calculate("-5")
        assert result == -5.0

    def test_unary_plus(self):
        result = calculate("+5")
        assert result == 5.0

    def test_double_unary(self):
        result = calculate("--5")
        assert result == 5.0

    def test_unary_in_expression(self):
        result = calculate("2 * -3")
        assert result == -6.0

    def test_complex_expression(self):
        result = calculate("2 + 3 * 4 - 5 / 2")
        assert result == 11.5  # 2 + 12 - 2.5

    def test_power_associativity(self):
        result = calculate("2 ** 3 ** 2")
        assert result == 512.0  # 2 ** (3 ** 2) = 2 ** 9

    def test_division_by_zero(self):
        with pytest.raises(ValueError, match="Division by zero"):
            calculate("5 / 0")

    def test_modulo_by_zero(self):
        with pytest.raises(ValueError, match="Modulo by zero"):
            calculate("5 % 0")


class TestVariables:
    """Test variable storage and retrieval."""

    def test_predefined_constants(self):
        result = calculate("pi")
        assert abs(result - math.pi) < 1e-10

    def test_e_constant(self):
        result = calculate("e")
        assert abs(result - math.e) < 1e-10

    def test_tau_constant(self):
        result = calculate("tau")
        assert abs(result - math.tau) < 1e-10

    def test_constants_in_expression(self):
        result = calculate("2 * pi")
        assert abs(result - 2 * math.pi) < 1e-10

    def test_ans_variable(self):
        evaluator = Evaluator()
        calculate("5 + 3", evaluator)  # Result: 8
        result = calculate("ans * 2", evaluator)  # Should be 8 * 2 = 16
        assert result == 16.0

    def test_ans_chaining(self):
        evaluator = Evaluator()
        calculate("10", evaluator)
        calculate("ans + 5", evaluator)  # 15
        result = calculate("ans * 2", evaluator)  # 30
        assert result == 30.0

    def test_ans_undefined(self):
        evaluator = Evaluator()
        with pytest.raises(ValueError, match="No previous result"):
            calculate("ans", evaluator)

    def test_custom_variable(self):
        evaluator = Evaluator()
        evaluator.set_variable("x", 10.0)
        result = calculate("x + 5", evaluator)
        assert result == 15.0

    def test_undefined_variable(self):
        with pytest.raises(ValueError, match="Undefined variable"):
            calculate("unknown_var")


class TestFunctions:
    """Test function calls."""

    def test_abs_positive(self):
        result = calculate("abs(5)")
        assert result == 5.0

    def test_abs_negative(self):
        result = calculate("abs(-5)")
        assert result == 5.0

    def test_sqrt(self):
        result = calculate("sqrt(16)")
        assert result == 4.0

    def test_sqrt_negative(self):
        result = calculate("sqrt(-1)")
        assert isinstance(result, complex)
        assert result.imag == 1.0

    def test_pow(self):
        result = calculate("pow(2, 3)")
        assert result == 8.0

    def test_min(self):
        result = calculate("min(3, 1, 4, 1, 5)")
        assert result == 1.0

    def test_max(self):
        result = calculate("max(3, 1, 4, 1, 5)")
        assert result == 5.0

    def test_round_no_precision(self):
        result = calculate("round(3.7)")
        assert result == 4.0

    def test_round_with_precision(self):
        result = calculate("round(3.14159, 2)")
        assert result == 3.14

    def test_floor(self):
        result = calculate("floor(3.7)")
        assert result == 3.0

    def test_ceil(self):
        result = calculate("ceil(3.2)")
        assert result == 4.0

    def test_sin(self):
        result = calculate("sin(0)")
        assert abs(result) < 1e-10

    def test_cos(self):
        result = calculate("cos(0)")
        assert abs(result - 1.0) < 1e-10

    def test_tan(self):
        result = calculate("tan(0)")
        assert abs(result) < 1e-10

    def test_trig_with_pi(self):
        result = calculate("sin(pi / 2)")
        assert abs(result - 1.0) < 1e-10

    def test_log(self):
        result = calculate("log(100)")
        assert abs(result - 2.0) < 1e-10

    def test_log_with_base(self):
        result = calculate("log(8, 2)")
        assert abs(result - 3.0) < 1e-10

    def test_ln(self):
        result = calculate("ln(e)")
        assert abs(result - 1.0) < 1e-10

    def test_exp(self):
        result = calculate("exp(0)")
        assert abs(result - 1.0) < 1e-10

    def test_exp_with_ln(self):
        result = calculate("exp(ln(5))")
        assert abs(result - 5.0) < 1e-10

    def test_nested_functions(self):
        result = calculate("abs(sin(0))")
        assert abs(result) < 1e-10

    def test_function_with_expression(self):
        result = calculate("sqrt(2 ** 2 + 3 ** 2)")
        assert abs(result - math.sqrt(13)) < 1e-10

    def test_unknown_function(self):
        with pytest.raises(ValueError, match="Unknown function"):
            calculate("unknown_func(5)")

    def test_wrong_argument_count(self):
        with pytest.raises(ValueError, match="takes exactly 1 argument"):
            calculate("abs(1, 2)")

    def test_log_negative(self):
        with pytest.raises(ValueError, match="must be positive"):
            calculate("log(-5)")

    def test_log_base_one(self):
        with pytest.raises(ValueError, match="base cannot be 1"):
            calculate("log(10, 1)")


class TestEdgeCases:
    """Test edge cases and error handling."""

    def test_very_large_number(self):
        result = calculate("10 ** 100")
        assert result == 1e100

    def test_very_small_number(self):
        result = calculate("10 ** -100")
        assert result == 1e-100

    def test_overflow_in_power(self):
        with pytest.raises(ValueError, match="overflow"):
            calculate("10 ** 1000")

    def test_overflow_in_exp(self):
        with pytest.raises(ValueError, match="overflow"):
            calculate("exp(1000)")

    def test_float_precision(self):
        result = calculate("0.1 + 0.2")
        # Due to floating point precision, this won't be exactly 0.3
        assert abs(result - 0.3) < 1e-10

    def test_integer_division(self):
        result = calculate("7 / 2")
        assert result == 3.5

    def test_negative_modulo(self):
        result = calculate("-10 % 3")
        # Python's modulo behavior with negative numbers
        assert result == 2.0

    def test_multiple_operations(self):
        result = calculate("1 + 2 - 3 * 4 / 5 + 6")
        expected = 1 + 2 - 3 * 4 / 5 + 6
        assert abs(result - expected) < 1e-10

    def test_parentheses_precedence(self):
        result1 = calculate("2 * 3 + 4")
        result2 = calculate("2 * (3 + 4)")
        assert result1 == 10.0
        assert result2 == 14.0


class TestIntegration:
    """Integration tests combining multiple features."""

    def test_formula_quadratic(self):
        # Quadratic formula: (-b ± sqrt(b^2 - 4ac)) / 2a
        # For x^2 + 5x + 6 = 0 (a=1, b=5, c=6)
        evaluator = Evaluator()
        evaluator.set_variable("a", 1.0)
        evaluator.set_variable("b", 5.0)
        evaluator.set_variable("c", 6.0)

        result = calculate("(-b + sqrt(b**2 - 4*a*c)) / (2*a)", evaluator)
        assert abs(result - (-2.0)) < 1e-10

    def test_distance_formula(self):
        # Distance = sqrt((x2-x1)^2 + (y2-y1)^2)
        evaluator = Evaluator()
        evaluator.set_variable("x1", 0.0)
        evaluator.set_variable("y1", 0.0)
        evaluator.set_variable("x2", 3.0)
        evaluator.set_variable("y2", 4.0)

        result = calculate("sqrt((x2-x1)**2 + (y2-y1)**2)", evaluator)
        assert abs(result - 5.0) < 1e-10

    def test_compound_interest(self):
        # A = P(1 + r)^t
        evaluator = Evaluator()
        evaluator.set_variable("P", 1000.0)  # Principal
        evaluator.set_variable("r", 0.05)    # Rate
        evaluator.set_variable("t", 10.0)    # Time

        result = calculate("P * (1 + r) ** t", evaluator)
        expected = 1000 * (1.05 ** 10)
        assert abs(result - expected) < 1e-8
