"""
scicalc - A command-line scientific calculator with REPL interface.

This package provides comprehensive mathematical capabilities including:
- Basic arithmetic operations
- Trigonometric functions
- Logarithmic and exponential functions
- Complex number support
- Graphing capabilities
- Interactive REPL interface
"""

__version__ = "0.1.0"
__author__ = "scicalc contributors"

from .parser import Parser
from .evaluator import Evaluator

__all__ = ["Parser", "Evaluator"]
