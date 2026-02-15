"""
scicalc - Scientific Calculator REPL

A command-line scientific calculator with REPL interface designed for students.
Provides comprehensive mathematical capabilities including basic arithmetic,
trigonometric functions, logarithms, exponentials, complex numbers, and graphing.
"""

__version__ = "0.1.0"
__author__ = "scicalc contributors"

from scicalc.parser import parse_expression
from scicalc.evaluator import evaluate

__all__ = ["parse_expression", "evaluate", "__version__"]
