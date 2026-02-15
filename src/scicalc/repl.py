"""
Enhanced REPL (Read-Eval-Print Loop) interface for scicalc.

Uses prompt_toolkit for advanced features:
- Command history with up/down arrows
- Syntax highlighting
- Auto-completion
- Multi-line editing
"""

import os
import sys
from pathlib import Path
from prompt_toolkit import PromptSession
from prompt_toolkit.completion import Completer, Completion
from prompt_toolkit.lexers import PygmentsLexer
from prompt_toolkit.styles import Style
from prompt_toolkit.history import FileHistory
from pygments.lexer import RegexLexer
from pygments.token import Token as PygToken
from .evaluator import Evaluator, calculate
from .parser import Parser
from .graphing import Plotter


class CalcLexer(RegexLexer):
    """Custom lexer for syntax highlighting mathematical expressions."""

    name = 'CalcLexer'

    tokens = {
        'root': [
            (r'\d+\.?\d*([eE][+-]?\d+)?', PygToken.Number),
            (r'[+\-*/%]|\*\*', PygToken.Operator),
            (r'[(),]', PygToken.Punctuation),
            (r'\b(sin|cos|tan|asin|acos|atan|sinh|cosh|tanh|'
             r'log|ln|exp|sqrt|abs|pow|min|max|round|floor|ceil|'
             r'pi|e|tau|ans)\b', PygToken.Name.Builtin),
            (r'[a-zA-Z_]\w*', PygToken.Name),
            (r'\s+', PygToken.Whitespace),
        ]
    }


class CalcCompleter(Completer):
    """Auto-completer for calculator functions and commands."""

    def __init__(self, evaluator: Evaluator):
        self.evaluator = evaluator

        # Built-in functions
        self.functions = [
            'sin', 'cos', 'tan', 'asin', 'acos', 'atan',
            'sinh', 'cosh', 'tanh',
            'log', 'ln', 'exp', 'sqrt', 'abs', 'pow',
            'min', 'max', 'round', 'floor', 'ceil',
        ]

        # Special commands
        self.commands = [
            'help', 'quit', 'exit', 'clear', 'vars', 'history',
            'mode', 'save', 'load', 'plot',
        ]

        # Constants
        self.constants = ['pi', 'e', 'tau', 'ans']

    def get_completions(self, document, complete_event):
        """Get completions for current input."""
        word = document.get_word_before_cursor()

        if not word:
            return

        # Get user-defined variables
        user_vars = [v for v in self.evaluator.variables.keys()
                    if v not in self.constants]

        # Combine all possible completions
        all_completions = (
            self.functions +
            self.commands +
            self.constants +
            user_vars
        )

        # Filter and yield matching completions
        for item in all_completions:
            if item.startswith(word.lower()):
                # Add description for different types
                if item in self.functions:
                    desc = "function"
                elif item in self.commands:
                    desc = "command"
                elif item in self.constants:
                    desc = "constant"
                else:
                    desc = "variable"

                yield Completion(
                    item,
                    start_position=-len(word),
                    display_meta=desc
                )


# Custom style for the REPL
repl_style = Style.from_dict({
    'prompt': '#00aa00 bold',
    'number': '#0000ff',
    'operator': '#aa00aa',
    'function': '#00aaaa',
    'error': '#ff0000',
})


class REPLInterface:
    """Enhanced REPL interface for scicalc."""

    def __init__(self):
        """Initialize the REPL interface."""
        self.evaluator = Evaluator()
        self.plotter = Plotter(self.evaluator)

        # Setup history file
        history_dir = Path.home() / '.scicalc'
        history_dir.mkdir(exist_ok=True)
        history_file = history_dir / 'history.txt'

        # Create prompt session with history and completion
        self.session = PromptSession(
            history=FileHistory(str(history_file)),
            completer=CalcCompleter(self.evaluator),
            lexer=PygmentsLexer(CalcLexer),
            style=repl_style,
        )

        self.running = True
        self.command_history = []

    def print_welcome(self):
        """Print welcome message."""
        print("╔═══════════════════════════════════════════════════════╗")
        print("║     scicalc v0.1.0 - Scientific Calculator REPL      ║")
        print("╚═══════════════════════════════════════════════════════╝")
        print()
        print("Features:")
        print("  • Up/Down arrows for command history")
        print("  • Tab for auto-completion")
        print("  • Syntax highlighting")
        print()
        print("Type 'help' for assistance or 'quit' to exit")
        print()

    def print_help(self):
        """Print help information."""
        help_text = """
╔═══════════════════════════════════════════════════════════════════════════╗
║                              SCICALC HELP                                  ║
╚═══════════════════════════════════════════════════════════════════════════╝

BASIC OPERATIONS:
  +, -, *, /        Arithmetic operations
  **                Exponentiation (2**3 = 8)
  %                 Modulo (10 % 3 = 1)
  ()                Parentheses for grouping

MATHEMATICAL FUNCTIONS:
  sin(x), cos(x), tan(x)       Trigonometric (radians)
  asin(x), acos(x), atan(x)    Inverse trig
  sinh(x), cosh(x), tanh(x)    Hyperbolic (if available)
  log(x)                       Base-10 logarithm
  log(x, base)                 Logarithm with custom base
  ln(x)                        Natural logarithm
  exp(x)                       Exponential (e^x)
  sqrt(x)                      Square root
  abs(x)                       Absolute value
  pow(x, y)                    Power (same as x**y)
  min(...), max(...)           Minimum/maximum
  round(x), floor(x), ceil(x)  Rounding functions

CONSTANTS:
  pi                π (3.14159...)
  e                 Euler's number (2.71828...)
  tau               τ = 2π (6.28318...)
  ans               Last calculation result

SPECIAL COMMANDS:
  help              Show this help message
  vars              List all variables
  clear             Clear the screen
  history           Show command history
  plot <expr>       Plot function(s) - see examples below
  quit, exit        Exit the calculator

EXAMPLES:
  scicalc> 2 + 2 * 3
  8.0

  scicalc> sin(pi / 2)
  1.0

  scicalc> sqrt(2**2 + 3**2)
  3.605551275463989

  scicalc> ans * 2
  7.211102550927978

  scicalc> plot sin(x)
  (Plots sine function from -10 to 10)

  scicalc> plot sin(x), cos(x)
  (Plots both sine and cosine on same graph)

  scicalc> plot x**2, x**3 [-5,5]
  (Plots x² and x³ from x=-5 to x=5)

TIPS:
  • Use up/down arrows to navigate history
  • Use Tab to auto-complete functions and variables
  • Expressions follow standard PEMDAS precedence
  • ans automatically stores your last result
  • Use plot command to visualize functions
"""
        print(help_text)

    def show_variables(self):
        """Show all defined variables."""
        print("\n═══ Variables ═══")

        # Constants
        print("\nConstants:")
        for name in ['pi', 'e', 'tau']:
            if name in self.evaluator.variables:
                value = self.evaluator.variables[name]
                print(f"  {name:10} = {value}")

        # Last result
        if self.evaluator.last_result is not None:
            print(f"\n  ans        = {self.evaluator.last_result}")

        # User-defined variables
        user_vars = {k: v for k, v in self.evaluator.variables.items()
                    if k not in ['pi', 'e', 'tau']}

        if user_vars:
            print("\nUser-defined:")
            for name, value in user_vars.items():
                print(f"  {name:10} = {value}")

        print()

    def show_history(self):
        """Show command history."""
        print("\n═══ Command History ═══")
        if not self.command_history:
            print("  (empty)")
        else:
            for i, cmd in enumerate(self.command_history[-20:], 1):
                print(f"  {i:3}. {cmd}")
        print()

    def handle_command(self, cmd: str) -> bool:
        """
        Handle special commands.

        Returns:
            True if command was handled, False otherwise
        """
        cmd = cmd.strip().lower()

        if cmd in ('quit', 'exit', 'q'):
            print("\nGoodbye! 👋")
            self.running = False
            return True

        elif cmd == 'help':
            self.print_help()
            return True

        elif cmd == 'clear':
            os.system('clear' if os.name == 'posix' else 'cls')
            self.print_welcome()
            return True

        elif cmd == 'vars':
            self.show_variables()
            return True

        elif cmd == 'history':
            self.show_history()
            return True

        elif cmd.startswith('plot '):
            self.handle_plot(cmd[5:].strip())
            return True

        return False

    def handle_plot(self, args: str):
        """
        Handle plot command.

        Usage:
            plot sin(x)                    # Plot single function
            plot sin(x), cos(x)            # Plot multiple functions
            plot x**2 [-5,5]               # Plot with custom range
            plot sin(x), cos(x) [-pi,pi]   # Multiple functions with range
        """
        try:
            # Parse the arguments
            # Look for range specification [min,max]
            x_range = (-10, 10)  # Default range

            import re
            range_match = re.search(r'\[(-?[\d.]+),\s*(-?[\d.]+)\]', args)
            if range_match:
                try:
                    x_min = float(range_match.group(1))
                    x_max = float(range_match.group(2))
                    x_range = (x_min, x_max)
                    # Remove range specification from args
                    args = args[:range_match.start()].strip()
                except ValueError:
                    print("  ✗ Error: Invalid range format. Use [min,max]")
                    return

            # Split by comma for multiple expressions
            expressions = [expr.strip() for expr in args.split(',')]

            if not expressions or not expressions[0]:
                print("  ✗ Error: No expression provided")
                print("  Usage: plot <expression> [range]")
                print("  Example: plot sin(x) [-10,10]")
                return

            # Plot the function(s)
            print(f"  Plotting {len(expressions)} function(s) from x={x_range[0]} to x={x_range[1]}...")

            if len(expressions) == 1:
                self.plotter.plot_function(
                    expressions[0],
                    x_range=x_range,
                    show=True
                )
            else:
                self.plotter.plot_multiple(
                    expressions,
                    x_range=x_range,
                    show=True
                )

            print("  ✓ Plot displayed")

        except Exception as e:
            print(f"  ✗ Plot error: {e}")

    def evaluate_expression(self, expression: str):
        """Evaluate a mathematical expression."""
        try:
            result = calculate(expression, self.evaluator)
            print(f"  = {result}")
            self.command_history.append(expression)
        except Exception as e:
            print(f"  ✗ Error: {e}")

    def run(self):
        """Run the REPL loop."""
        self.print_welcome()

        while self.running:
            try:
                # Get input with prompt_toolkit features
                text = self.session.prompt('scicalc> ')

                # Skip empty input
                if not text.strip():
                    continue

                # Handle special commands
                if self.handle_command(text):
                    continue

                # Evaluate mathematical expression
                self.evaluate_expression(text)

            except KeyboardInterrupt:
                print("\n(Use 'quit' or 'exit' to exit)")
                continue

            except EOFError:
                print("\nGoodbye! 👋")
                break

            except Exception as e:
                print(f"Unexpected error: {e}")


def start_repl():
    """Start the enhanced REPL interface."""
    repl = REPLInterface()
    repl.run()


if __name__ == '__main__':
    start_repl()
