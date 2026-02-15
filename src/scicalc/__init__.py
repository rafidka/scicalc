"""
scicalc - Scientific Calculator REPL

A command-line scientific calculator with REPL interface designed for students.
Provides comprehensive mathematical capabilities including basic arithmetic,
trigonometric functions, logarithms, exponentials, complex numbers, and graphing.
"""

__version__ = "0.1.0"
__author__ = "scicalc contributors"

from scicalc.parser import Parser
from scicalc.evaluator import Evaluator

__all__ = ["Parser", "Evaluator", "__version__"]
