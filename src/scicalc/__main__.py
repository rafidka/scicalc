"""
Main entry point for scicalc.

Provides both CLI and enhanced REPL interface.
"""

import sys
from .evaluator import calculate, Evaluator


def main():
    """Main entry point for the calculator."""
    # Check for --help or -h flags
    if len(sys.argv) > 1 and sys.argv[1] in ('--help', '-h', 'help'):
        _print_cli_help()
        sys.exit(0)

    # Check for --version or -v flags
    if len(sys.argv) > 1 and sys.argv[1] in ('--version', '-v', 'version'):
        print("scicalc v0.1.0")
        print("Scientific Calculator with REPL")
        print("Python 3.9+")
        sys.exit(0)

    if len(sys.argv) > 1:
        # CLI mode: Evaluate expression from command line
        evaluator = Evaluator()
        expression = ' '.join(sys.argv[1:])
        try:
            result = calculate(expression, evaluator)
            print(result)
        except ValueError as e:
            print(f"✗ Error: {e}", file=sys.stderr)
            sys.exit(1)
        except ZeroDivisionError:
            print(f"✗ Error: Division by zero", file=sys.stderr)
            sys.exit(1)
        except OverflowError:
            print(f"✗ Error: Result too large (overflow)", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"✗ Unexpected error: {e}", file=sys.stderr)
            print(f"Please report this issue at: https://github.com/rafidka/scicalc/issues", file=sys.stderr)
            sys.exit(1)
    else:
        # Enhanced REPL mode with prompt_toolkit
        try:
            from .repl import start_repl
            start_repl()
        except ImportError:
            # Fallback to basic REPL if prompt_toolkit not available
            print("╔══════════════════════════════════════════════════════════╗")
            print("║  Note: Enhanced REPL features not available             ║")
            print("║  Install with: pip install prompt-toolkit pygments      ║")
            print("║  Falling back to basic REPL...                          ║")
            print("╚══════════════════════════════════════════════════════════╝")
            print()
            _basic_repl()


def _print_cli_help():
    """Print command-line help."""
    help_text = """
╔═══════════════════════════════════════════════════════════════════════════╗
║                         SCICALC - Scientific Calculator                    ║
╚═══════════════════════════════════════════════════════════════════════════╝

USAGE:
    scicalc [EXPRESSION]           Evaluate expression and print result
    scicalc                        Start interactive REPL
    scicalc --help                 Show this help message
    scicalc --version              Show version information

EXAMPLES:
    scicalc "2 + 2"                → 4.0
    scicalc "sin(pi/2)"            → 1.0
    scicalc "sqrt(2**2 + 3**2)"    → 3.605551275463989
    scicalc "log(100, 2)"          → 6.643856189774724

FEATURES:
    • Full expression parsing with operator precedence (PEMDAS)
    • Basic arithmetic: +, -, *, /, **, %
    • Trigonometric: sin, cos, tan, asin, acos, atan, atan2
    • Hyperbolic: sinh, cosh, tanh
    • Logarithms: ln, log, log10, log2, exp
    • Complex numbers: magnitude, phase, conjugate, to_polar, from_polar
    • Constants: pi, e, tau
    • Interactive REPL with history, syntax highlighting, and tab completion

INTERACTIVE MODE:
    When started without arguments, scicalc opens an interactive REPL with:
    • Command history (↑/↓ arrows)
    • Tab auto-completion
    • Syntax highlighting
    • Variable storage (results saved in 'ans')
    • Special commands: help, vars, history, clear, quit

DOCUMENTATION:
    Full documentation: https://github.com/rafidka/scicalc
    Report issues: https://github.com/rafidka/scicalc/issues
"""
    print(help_text)


def _basic_repl():
    """Fallback basic REPL if prompt_toolkit is not available."""
    evaluator = Evaluator()
    print("scicalc v0.1.0 - Scientific Calculator")
    print("Type 'quit' or 'exit' to exit, 'help' for help")
    print()

    while True:
        try:
            expression = input("scicalc> ").strip()

            if not expression:
                continue

            if expression.lower() in ('quit', 'exit', 'q'):
                print("Goodbye!")
                break

            if expression.lower() == 'help':
                print("Available operations:")
                print("  Basic: +, -, *, /, **, %")
                print("  Functions: sin, cos, tan, log, ln, exp, sqrt, abs")
                print("  Constants: pi, e, tau")
                print("  Variables: Store last result in 'ans'")
                print()
                continue

            result = calculate(expression, evaluator)
            print(result)

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break
        except ValueError as e:
            print(f"✗ Error: {e}")
        except ZeroDivisionError:
            print(f"✗ Error: Division by zero")
        except OverflowError:
            print(f"✗ Error: Result too large (overflow)")
        except Exception as e:
            print(f"✗ Unexpected error: {e}")
            print(f"Please report at: https://github.com/rafidka/scicalc/issues")


if __name__ == "__main__":
    main()
