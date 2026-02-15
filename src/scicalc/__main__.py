"""
Main entry point for scicalc.

This module provides a simple CLI interface (basic version).
The full REPL interface will be implemented in Task 5.
"""

import sys
from .parser import Parser
from .evaluator import Evaluator, calculate


def main():
    """Main entry point for the calculator."""
    evaluator = Evaluator()

    if len(sys.argv) > 1:
        # Evaluate expression from command line
        expression = ' '.join(sys.argv[1:])
        try:
            result = calculate(expression, evaluator)
            print(result)
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        # Simple REPL (will be enhanced in Task 5)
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
                    print("  Example: 2 + 2 * 3")
                    print("  Example: sin(pi/2)")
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
