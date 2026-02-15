"""
Main entry point for scicalc.

Provides both CLI and enhanced REPL interface.
"""

import sys
from .evaluator import calculate, Evaluator
from .repl import start_repl


def main():
    """Main entry point for the calculator."""
    if len(sys.argv) > 1:
        # CLI mode: Evaluate expression from command line
        evaluator = Evaluator()
        expression = ' '.join(sys.argv[1:])
        try:
            result = calculate(expression, evaluator)
            print(result)
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        # Enhanced REPL mode with prompt_toolkit
        try:
            start_repl()
        except ImportError:
            # Fallback to basic REPL if prompt_toolkit not available
            print("Note: Install prompt_toolkit for enhanced REPL features")
            print("      pip install prompt-toolkit pygments")
            print()
            _basic_repl()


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
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
