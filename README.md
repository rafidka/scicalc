# scicalc - Scientific Calculator REPL

A powerful command-line scientific calculator with an interactive REPL interface, designed for students and anyone who needs quick access to mathematical computations.

## Features

- **Basic Arithmetic**: Addition, subtraction, multiplication, division, exponentiation, modulo
- **Operator Precedence**: Proper PEMDAS/BODMAS order of operations
- **Variables**: Store and use variables, including automatic `ans` for last result
- **Functions**: Built-in mathematical functions (sin, cos, tan, log, ln, exp, sqrt, abs, etc.)
- **Constants**: Pre-defined constants (pi, e, tau)
- **Expression Parser**: Full expression parsing with parentheses support
- **Interactive REPL**: User-friendly command-line interface

## Installation

### From Source

```bash
# Clone the repository
git clone https://github.com/rafidka/scicalc.git
cd scicalc

# Install in development mode
pip install -e .

# Or install with development dependencies
pip install -e ".[dev]"
```

### Requirements

- Python 3.9 or higher
- numpy >= 1.21.0
- matplotlib >= 3.5.0
- prompt-toolkit >= 3.0.0

## Usage

### Interactive REPL

Simply run `scicalc` to start the interactive calculator:

```bash
scicalc
```

Example session:

```
scicalc v0.1.0 - Scientific Calculator
Type 'quit' or 'exit' to exit, 'help' for help

scicalc> 2 + 2
4.0

scicalc> 2 ** 8
256.0

scicalc> sin(pi / 2)
1.0

scicalc> sqrt(2 ** 2 + 3 ** 2)
3.605551275463989

scicalc> ans * 2
7.211102550927978

scicalc> help
Available operations:
  Basic: +, -, *, /, **, %
  Functions: sin, cos, tan, log, ln, exp, sqrt, abs
  Constants: pi, e, tau
  Variables: Store last result in 'ans'
  Example: 2 + 2 * 3
  Example: sin(pi/2)

scicalc> quit
Goodbye!
```

### Command Line

You can also evaluate expressions directly from the command line:

```bash
scicalc "2 + 2"
# Output: 4.0

scicalc "sin(pi / 2)"
# Output: 1.0

scicalc "sqrt(16)"
# Output: 4.0
```

## Supported Operations

### Basic Arithmetic

- `+` : Addition
- `-` : Subtraction
- `*` : Multiplication
- `/` : Division
- `**` : Exponentiation
- `%` : Modulo

### Mathematical Functions

- `abs(x)` : Absolute value
- `sqrt(x)` : Square root
- `pow(x, y)` : Power (x^y)
- `exp(x)` : Exponential (e^x)
- `ln(x)` : Natural logarithm
- `log(x)` : Base-10 logarithm
- `log(x, base)` : Logarithm with custom base
- `sin(x)`, `cos(x)`, `tan(x)` : Trigonometric functions (radians)
- `asin(x)`, `acos(x)`, `atan(x)` : Inverse trigonometric functions
- `floor(x)`, `ceil(x)` : Floor and ceiling functions
- `round(x)`, `round(x, n)` : Rounding
- `min(...)`, `max(...)` : Minimum and maximum

### Constants

- `pi` : π (3.14159...)
- `e` : Euler's number (2.71828...)
- `tau` : τ = 2π (6.28318...)

### Variables

- `ans` : Automatically stores the result of the last calculation
- Custom variables can be set programmatically (full variable assignment coming in future updates)

## Examples

### Basic Calculations

```python
scicalc> 2 + 3 * 4
14.0

scicalc> (2 + 3) * 4
20.0

scicalc> 2 ** 10
1024.0

scicalc> 17 % 5
2.0
```

### Using Functions

```python
scicalc> sqrt(144)
12.0

scicalc> abs(-42)
42.0

scicalc> log(1000)
3.0

scicalc> ln(e)
1.0

scicalc> exp(2)
7.38905609893065
```

### Trigonometry

```python
scicalc> sin(pi / 6)
0.49999999999999994

scicalc> cos(pi)
-1.0

scicalc> tan(pi / 4)
0.9999999999999999
```

### Using Constants and Variables

```python
scicalc> pi * 2
6.283185307179586

scicalc> e ** 2
7.38905609893065

scicalc> 2 * pi
6.283185307179586

scicalc> ans / 2
3.141592653589793
```

### Complex Expressions

```python
scicalc> sqrt(2 ** 2 + 3 ** 2)
3.605551275463989

scicalc> (sin(pi/4) ** 2) + (cos(pi/4) ** 2)
1.0

scicalc> log(1000, 10)
3.0
```

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=scicalc

# Run specific test file
pytest tests/test_parser.py
```

### Code Style

This project uses `black` for code formatting and `flake8` for linting:

```bash
# Format code
black src/ tests/

# Run linter
flake8 src/ tests/
```

## Architecture

The calculator is built with a clean separation of concerns:

- **Lexer** (`parser.py`): Tokenizes input strings into tokens
- **Parser** (`parser.py`): Builds an Abstract Syntax Tree (AST) from tokens
- **Evaluator** (`evaluator.py`): Evaluates the AST and computes results
- **REPL** (`__main__.py`): Provides the interactive interface

The parser implements a recursive descent parser with proper operator precedence:
1. Expression (lowest precedence): `+`, `-`
2. Term: `*`, `/`, `%`
3. Power (right-associative): `**`
4. Unary: `+x`, `-x`
5. Primary (highest precedence): numbers, variables, function calls, parentheses

## Roadmap

- [x] Basic arithmetic operations
- [x] Expression parser with operator precedence
- [x] Variable storage system
- [x] Basic mathematical functions
- [ ] Enhanced REPL with syntax highlighting and auto-completion
- [ ] Degree/radian mode support for trigonometry
- [ ] Complex number support
- [ ] Graphing capabilities
- [ ] History and session save/load
- [ ] Plugin system for custom functions

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Authors

- scicalc contributors

## Acknowledgments

- Built with Python's excellent math library
- Uses numpy for numerical computations
- Will use matplotlib for graphing (coming soon)
- Will use prompt-toolkit for enhanced REPL (coming soon)
