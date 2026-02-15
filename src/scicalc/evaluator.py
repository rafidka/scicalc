"""
Expression evaluator for scicalc.

This module evaluates the AST produced by the parser and manages variables.
"""

import math
from typing import Dict, Any, Union
from .parser import (
    ASTNode, NumberNode, VariableNode, BinaryOpNode,
    UnaryOpNode, FunctionCallNode, Parser
)
from .functions import trigonometric, logarithmic, complex_ops


class Evaluator:
    """
    Evaluates mathematical expressions from an AST.

    Manages variable storage and provides basic mathematical functions.
    """

    def __init__(self):
        """Initialize the evaluator with default variables."""
        self.variables: Dict[str, Union[float, complex]] = {
            'pi': math.pi,
            'e': math.e,
            'tau': math.tau,
        }
        self.last_result = None  # Store the last result as 'ans'

    def set_variable(self, name: str, value: Union[float, complex]):
        """Set a variable value."""
        self.variables[name] = value

    def get_variable(self, name: str) -> Union[float, complex]:
        """Get a variable value."""
        if name == 'ans':
            if self.last_result is None:
                raise ValueError("No previous result (ans is not defined)")
            return self.last_result

        if name not in self.variables:
            raise ValueError(f"Undefined variable: {name}")

        return self.variables[name]

    def evaluate(self, node: ASTNode) -> Union[float, complex]:
        """Evaluate an AST node and return the result."""
        result = self._evaluate_node(node)
        self.last_result = result
        return result

    def _evaluate_node(self, node: ASTNode) -> Union[float, complex]:
        """Internal method to evaluate a node."""
        if isinstance(node, NumberNode):
            return node.value

        elif isinstance(node, VariableNode):
            return self.get_variable(node.name)

        elif isinstance(node, UnaryOpNode):
            operand = self._evaluate_node(node.operand)
            if node.operator == '+':
                return +operand
            elif node.operator == '-':
                return -operand
            else:
                raise ValueError(f"Unknown unary operator: {node.operator}")

        elif isinstance(node, BinaryOpNode):
            left = self._evaluate_node(node.left)
            right = self._evaluate_node(node.right)

            if node.operator == '+':
                return left + right
            elif node.operator == '-':
                return left - right
            elif node.operator == '*':
                return left * right
            elif node.operator == '/':
                if right == 0:
                    raise ValueError("Division by zero")
                return left / right
            elif node.operator == '**':
                try:
                    return left ** right
                except OverflowError:
                    raise ValueError("Result too large (overflow)")
            elif node.operator == '%':
                if right == 0:
                    raise ValueError("Modulo by zero")
                return left % right
            else:
                raise ValueError(f"Unknown binary operator: {node.operator}")

        elif isinstance(node, FunctionCallNode):
            return self._evaluate_function(node.name, node.arguments)

        else:
            raise ValueError(f"Unknown node type: {type(node)}")

    def _evaluate_function(
        self, name: str, arguments: list
    ) -> Union[float, complex]:
        """Evaluate a function call."""
        # Evaluate all arguments
        args = [self._evaluate_node(arg) for arg in arguments]

        # Basic math functions
        if name == 'abs':
            if len(args) != 1:
                raise ValueError(f"abs() takes exactly 1 argument ({len(args)} given)")
            return abs(args[0])

        elif name == 'sqrt':
            if len(args) != 1:
                raise ValueError(f"sqrt() takes exactly 1 argument ({len(args)} given)")
            if args[0] < 0:
                # Return complex number for negative input
                return complex(0, math.sqrt(-args[0]))
            return math.sqrt(args[0])

        elif name == 'pow':
            if len(args) != 2:
                raise ValueError(f"pow() takes exactly 2 arguments ({len(args)} given)")
            try:
                return args[0] ** args[1]
            except OverflowError:
                raise ValueError("Result too large (overflow)")

        elif name == 'min':
            if len(args) < 1:
                raise ValueError("min() requires at least 1 argument")
            return min(args)

        elif name == 'max':
            if len(args) < 1:
                raise ValueError("max() requires at least 1 argument")
            return max(args)

        elif name == 'round':
            if len(args) == 1:
                return round(args[0])
            elif len(args) == 2:
                return round(args[0], int(args[1]))
            else:
                raise ValueError(
                    f"round() takes 1 or 2 arguments ({len(args)} given)"
                )

        elif name == 'floor':
            if len(args) != 1:
                raise ValueError(f"floor() takes exactly 1 argument ({len(args)} given)")
            return math.floor(args[0])

        elif name == 'ceil':
            if len(args) != 1:
                raise ValueError(f"ceil() takes exactly 1 argument ({len(args)} given)")
            return math.ceil(args[0])

        # Trigonometric functions (Task 3 - comprehensive implementation)
        elif name == 'sin':
            if len(args) != 1:
                raise ValueError(f"sin() takes exactly 1 argument ({len(args)} given)")
            return trigonometric.sin(args[0])

        elif name == 'cos':
            if len(args) != 1:
                raise ValueError(f"cos() takes exactly 1 argument ({len(args)} given)")
            return trigonometric.cos(args[0])

        elif name == 'tan':
            if len(args) != 1:
                raise ValueError(f"tan() takes exactly 1 argument ({len(args)} given)")
            return trigonometric.tan(args[0])

        elif name == 'asin':
            if len(args) != 1:
                raise ValueError(f"asin() takes exactly 1 argument ({len(args)} given)")
            return trigonometric.asin(args[0])

        elif name == 'acos':
            if len(args) != 1:
                raise ValueError(f"acos() takes exactly 1 argument ({len(args)} given)")
            return trigonometric.acos(args[0])

        elif name == 'atan':
            if len(args) != 1:
                raise ValueError(f"atan() takes exactly 1 argument ({len(args)} given)")
            return trigonometric.atan(args[0])

        elif name == 'atan2':
            if len(args) != 2:
                raise ValueError(f"atan2() takes exactly 2 arguments ({len(args)} given)")
            return trigonometric.atan2(args[0], args[1])

        # Hyperbolic functions (Task 3)
        elif name == 'sinh':
            if len(args) != 1:
                raise ValueError(f"sinh() takes exactly 1 argument ({len(args)} given)")
            return trigonometric.sinh(args[0])

        elif name == 'cosh':
            if len(args) != 1:
                raise ValueError(f"cosh() takes exactly 1 argument ({len(args)} given)")
            return trigonometric.cosh(args[0])

        elif name == 'tanh':
            if len(args) != 1:
                raise ValueError(f"tanh() takes exactly 1 argument ({len(args)} given)")
            return trigonometric.tanh(args[0])

        # Logarithmic functions (Task 3 - comprehensive implementation)
        elif name == 'log':
            if len(args) == 1:
                return logarithmic.log(args[0])
            elif len(args) == 2:
                return logarithmic.log(args[0], args[1])
            else:
                raise ValueError(
                    f"log() takes 1 or 2 arguments ({len(args)} given)"
                )

        elif name == 'log10':
            if len(args) != 1:
                raise ValueError(f"log10() takes exactly 1 argument ({len(args)} given)")
            return logarithmic.log10(args[0])

        elif name == 'log2':
            if len(args) != 1:
                raise ValueError(f"log2() takes exactly 1 argument ({len(args)} given)")
            return logarithmic.log2(args[0])

        elif name == 'ln':
            if len(args) != 1:
                raise ValueError(f"ln() takes exactly 1 argument ({len(args)} given)")
            return logarithmic.ln(args[0])

        elif name == 'exp':
            if len(args) != 1:
                raise ValueError(f"exp() takes exactly 1 argument ({len(args)} given)")
            return logarithmic.exp(args[0])

        # Complex number functions (Task 4)
        elif name == 'magnitude':
            if len(args) != 1:
                raise ValueError(f"magnitude() takes exactly 1 argument ({len(args)} given)")
            return complex_ops.magnitude(args[0])

        elif name == 'phase':
            if len(args) == 1:
                return complex_ops.phase(args[0])
            elif len(args) == 2:
                # Second argument is boolean for degrees
                return complex_ops.phase(args[0], degrees=bool(args[1]))
            else:
                raise ValueError(f"phase() takes 1 or 2 arguments ({len(args)} given)")

        elif name == 'conjugate':
            if len(args) != 1:
                raise ValueError(f"conjugate() takes exactly 1 argument ({len(args)} given)")
            return complex_ops.conjugate(args[0])

        elif name == 'to_polar':
            if len(args) == 1:
                return complex_ops.to_polar(args[0])
            elif len(args) == 2:
                return complex_ops.to_polar(args[0], degrees=bool(args[1]))
            else:
                raise ValueError(f"to_polar() takes 1 or 2 arguments ({len(args)} given)")

        elif name == 'from_polar':
            if len(args) == 2:
                return complex_ops.from_polar(args[0], args[1])
            elif len(args) == 3:
                return complex_ops.from_polar(args[0], args[1], degrees=bool(args[2]))
            else:
                raise ValueError(f"from_polar() takes 2 or 3 arguments ({len(args)} given)")

        else:
            raise ValueError(f"Unknown function: {name}()")


def calculate(expression: str, evaluator: Evaluator = None) -> Union[float, complex]:
    """
    Convenience function to parse and evaluate an expression in one step.

    Args:
        expression: The mathematical expression to evaluate
        evaluator: Optional evaluator instance (creates new one if not provided)

    Returns:
        The result of the evaluation

    Example:
        >>> calculate("2 + 2")
        4.0
        >>> calculate("sin(pi/2)")
        1.0
    """
    if evaluator is None:
        evaluator = Evaluator()

    parser = Parser(expression)
    ast = parser.parse()
    return evaluator.evaluate(ast)
