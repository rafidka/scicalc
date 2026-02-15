"""
Expression evaluator for scicalc.

This module evaluates the AST produced by the parser and manages variables.
"""

import math
from typing import Dict, Any, Union
from .parser import (
    ASTNode, NumberNode, VariableNode, BinaryOpNode,
    UnaryOpNode, FunctionCallNode
)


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

        # Basic math functions (will be extended in later tasks)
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

        # Trigonometric functions (basic versions - will be extended in Task 3)
        elif name in ('sin', 'cos', 'tan', 'asin', 'acos', 'atan'):
            if len(args) != 1:
                raise ValueError(
                    f"{name}() takes exactly 1 argument ({len(args)} given)"
                )
            func = getattr(math, name)
            try:
                return func(args[0])
            except (ValueError, TypeError) as e:
                raise ValueError(f"Error in {name}(): {e}")

        # Logarithmic functions (basic versions - will be extended in Task 3)
        elif name == 'log':
            if len(args) == 1:
                if args[0] <= 0:
                    raise ValueError("log() argument must be positive")
                return math.log10(args[0])
            elif len(args) == 2:
                if args[0] <= 0 or args[1] <= 0:
                    raise ValueError("log() arguments must be positive")
                if args[1] == 1:
                    raise ValueError("log() base cannot be 1")
                return math.log(args[0], args[1])
            else:
                raise ValueError(
                    f"log() takes 1 or 2 arguments ({len(args)} given)"
                )

        elif name == 'ln':
            if len(args) != 1:
                raise ValueError(f"ln() takes exactly 1 argument ({len(args)} given)")
            if args[0] <= 0:
                raise ValueError("ln() argument must be positive")
            return math.log(args[0])

        elif name == 'exp':
            if len(args) != 1:
                raise ValueError(f"exp() takes exactly 1 argument ({len(args)} given)")
            try:
                return math.exp(args[0])
            except OverflowError:
                raise ValueError("Result too large (overflow)")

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
    from .parser import Parser

    if evaluator is None:
        evaluator = Evaluator()

    parser = Parser(expression)
    ast = parser.parse()
    return evaluator.evaluate(ast)
