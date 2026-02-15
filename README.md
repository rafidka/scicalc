# scicalc - Scientific Calculator REPL

[![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A powerful, user-friendly command-line scientific calculator with REPL (Read-Eval-Print Loop) interface, designed specifically for students in mathematics, physics, chemistry, and engineering.

## Quick Start

```bash
# Install
pip install -e .

# Run the calculator
python -m scicalc

# Try some calculations
scicalc> 2 + 2
  = 4.0

scicalc> sin(pi/2)
  = 1.0

scicalc> sqrt(-16)
  = 4j

scicalc> help
[Shows all available commands]
```

## Features

### ✨ Complete Feature Set (v0.1.0)

All core features are now implemented and ready to use!

- ✅ **Basic Arithmetic**: Addition, subtraction, multiplication, division, exponentiation, modulo
- ✅ **Trigonometric Functions**: sin, cos, tan, asin, acos, atan, atan2, sinh, cosh, tanh
- ✅ **Logarithms & Exponentials**: ln, log (base 10), log2, custom base logarithms, exp
- ✅ **Complex Numbers**: Full support for complex arithmetic, magnitude, phase, conjugate, polar conversion
- ✅ **Graphing**: Plot functions with matplotlib, multiple functions per plot, export to PNG/PDF/SVG/EPS
- ✅ **Interactive REPL**: Command history, syntax highlighting, auto-completion, special commands
- ✅ **Variable Storage**: Store and reuse calculations with the `ans` variable and custom variables
- ✅ **Mathematical Constants**: pi, e, tau built-in
- ✅ **Comprehensive Error Handling**: Clear error messages for all operations

## Installation

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Install from Source

```bash
# Clone the repository
git clone https://github.com/rafidka/scicalc.git
cd scicalc

# Install in development mode (recommended for contributors)
pip install -e .

# Or install with development dependencies
pip install -e ".[dev]"
```

### Install from PyPI (Coming Soon)

```bash
pip install scicalc
```

## Usage

### Starting the Calculator

```bash
# Run directly
python -m scicalc

# Or if installed
scicalc
```

### Example Usage

#### Basic Arithmetic
```
scicalc> 2 + 2
  = 4.0

scicalc> 2 ** 10
  = 1024.0

scicalc> (5 + 3) * 2
  = 16.0
```

#### Trigonometric Functions
```
scicalc> sin(pi/2)
  = 1.0

scicalc> cos(0)
  = 1.0

scicalc> tan(pi/4)
  = 0.9999999999999999
```

#### Logarithms and Exponentials
```
scicalc> log(100)
  = 2.0

scicalc> ln(e)
  = 1.0

scicalc> exp(1)
  = 2.718281828459045
```

#### Complex Numbers
```
scicalc> sqrt(-1)
  = 1j

scicalc> magnitude(3+4j)
  = 5.0

scicalc> phase(1+1j)
  = 0.7853981633974483
```

#### Using Variables
```
scicalc> 5 * 3
  = 15.0

scicalc> ans + 10
  = 25.0

scicalc> ans ** 2
  = 625.0
```

#### Special Commands
```
scicalc> help
[Shows comprehensive help]

scicalc> vars
[Lists all variables and constants]

scicalc> history
[Shows command history]

scicalc> clear
[Clears the screen]

scicalc> quit
Goodbye! 👋
```

For graphing examples, see [examples/README.md](examples/README.md)

## Function Reference

### Basic Arithmetic
- `+`, `-`, `*`, `/` - Addition, subtraction, multiplication, division
- `**` - Exponentiation (e.g., `2**3` = 8)
- `%` - Modulo (remainder)
- `()` - Parentheses for grouping

### Trigonometric Functions
- `sin(x)`, `cos(x)`, `tan(x)` - Basic trig functions (radians)
- `asin(x)`, `acos(x)`, `atan(x)` - Inverse trig functions
- `atan2(y, x)` - Two-argument arctangent
- `sinh(x)`, `cosh(x)`, `tanh(x)` - Hyperbolic functions

### Logarithmic and Exponential
- `ln(x)` - Natural logarithm (base e)
- `log(x)` - Base-10 logarithm
- `log(x, base)` - Custom base logarithm
- `log2(x)` - Base-2 logarithm
- `log10(x)` - Base-10 logarithm (same as log)
- `exp(x)` - Exponential (e^x)

### Complex Number Operations
- `sqrt(x)` - Square root (returns complex for negative x)
- `magnitude(z)` - Absolute value/magnitude of complex number
- `phase(z)` - Phase/argument of complex number (radians)
- `phase(z, degrees)` - Phase in degrees if second argument is true
- `conjugate(z)` - Complex conjugate
- `to_polar(z)` - Convert to polar form (r, θ)
- `from_polar(r, theta)` - Convert from polar to rectangular

### Other Mathematical Functions
- `abs(x)` - Absolute value
- `pow(x, y)` - Power function (same as x**y)
- `min(a, b, ...)` - Minimum of arguments
- `max(a, b, ...)` - Maximum of arguments
- `round(x)` or `round(x, n)` - Round to n decimal places
- `floor(x)` - Round down to integer
- `ceil(x)` - Round up to integer

### Constants
- `pi` - π (3.14159...)
- `e` - Euler's number (2.71828...)
- `tau` - τ = 2π (6.28318...)
- `ans` - Result of last calculation

### Special REPL Commands
- `help` - Show comprehensive help
- `vars` - List all variables and constants
- `history` - Show command history
- `clear` - Clear the screen
- `quit`, `exit` - Exit the calculator

## Graphing

Scicalc includes powerful graphing capabilities using matplotlib:

```python
from scicalc.graphing import plot_function, plot_multiple

# Plot a single function
plot_function("sin(x)", x_range=(-6.28, 6.28))

# Plot multiple functions
plot_multiple(
    ["sin(x)", "cos(x)", "tan(x)"],
    x_range=(-3.14, 3.14),
    labels=["Sine", "Cosine", "Tangent"],
    title="Trig Functions"
)

# Save to file
plot_function("x**2", x_range=(-5, 5), save_path="parabola.png")
```

For more examples, see [examples/graphing_examples.py](examples/graphing_examples.py) and [examples/README.md](examples/README.md).

## Development

### Setting Up Development Environment

```bash
# Clone the repository
git clone https://github.com/rafidka/scicalc.git
cd scicalc

# Install development dependencies
pip install -e ".[dev]"
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=scicalc --cov-report=html

# Run specific test file
pytest tests/test_arithmetic.py
```

### Code Quality

```bash
# Format code with black
black src/ tests/

# Run linter
flake8 src/ tests/

# Type checking
mypy src/
```

## Project Structure

```
scicalc/
├── README.md              # This file
├── PROJECT.md             # Detailed project documentation
├── pyproject.toml         # Project configuration and dependencies
├── src/
│   └── scicalc/
│       ├── __init__.py    # Package initialization
│       ├── __main__.py    # Main entry point
│       ├── repl.py        # REPL interface (Task 5)
│       ├── parser.py      # Expression parser (Task 2)
│       ├── evaluator.py   # Expression evaluator (Task 2)
│       ├── functions/     # Mathematical functions
│       │   ├── arithmetic.py
│       │   ├── trigonometric.py
│       │   ├── logarithmic.py
│       │   └── complex_ops.py
│       ├── graphing/      # Graphing capabilities (Task 6)
│       │   └── plotter.py
│       └── utils/         # Utility functions
│           └── helpers.py
└── tests/                 # Test suite
    ├── test_arithmetic.py
    ├── test_trigonometric.py
    ├── test_logarithmic.py
    ├── test_complex.py
    └── test_graphing.py
```

## Roadmap

### ✅ Phase 1: Foundation (Complete)
- [x] Task 1: Project setup and structure
- [x] Task 2: Core parser and evaluator
- [x] Task 3: Mathematical functions (trigonometry, logarithms)

### ✅ Phase 2: Advanced Features (Complete)
- [x] Task 4: Complex numbers support
- [x] Task 5: Interactive REPL interface
- [x] Task 6: Graphing capabilities

### ✅ Phase 3: Polish (Complete)
- [x] Task 7: Integration, documentation, and final testing

**Status**: All planned features for v0.1.0 are complete! 🎉

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built with [NumPy](https://numpy.org/) for numerical computations
- [Matplotlib](https://matplotlib.org/) for graphing capabilities
- [prompt_toolkit](https://python-prompt-toolkit.readthedocs.io/) for the interactive REPL
- Inspired by the needs of students in STEM fields

## Support

If you encounter any issues or have questions, please [open an issue](https://github.com/rafidka/scicalc/issues) on GitHub.

## Authors

- scicalc contributors

---

**Note**: This is an educational project. While we strive for accuracy, always verify critical calculations with other tools.
