# scicalc - Scientific Calculator REPL

[![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A powerful, user-friendly command-line scientific calculator with REPL (Read-Eval-Print Loop) interface, designed specifically for students in mathematics, physics, chemistry, and engineering.

## Features

### ✨ Current Features (v0.1.0)
- ✅ **Full Expression Parsing**: Complete mathematical expression parser with operator precedence
- ✅ **Basic Arithmetic**: Addition, subtraction, multiplication, division, exponentiation (`**`), modulo (`%`)
- ✅ **Trigonometric Functions**: `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `atan2`
- ✅ **Hyperbolic Functions**: `sinh`, `cosh`, `tanh`
- ✅ **Logarithms & Exponentials**: `ln`, `log`, `log10`, `log2`, `exp` (with custom base support)
- ✅ **Complex Numbers**: Full support for complex arithmetic and operations (`magnitude`, `phase`, `conjugate`, `to_polar`, `from_polar`)
- ✅ **Graphing**: Plot single or multiple functions with matplotlib, export to PNG/PDF/SVG
- ✅ **Interactive REPL**: Command history, syntax highlighting, tab auto-completion with prompt_toolkit
- ✅ **Variable Storage**: Store and reuse calculations with automatic `ans` variable
- ✅ **Mathematical Constants**: Built-in `pi`, `e`, and `tau`

## Installation

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Setting Up a Virtual Environment (Recommended)

Using a virtual environment is **highly recommended** to avoid dependency conflicts and ensure proper package isolation. This prevents errors like:
- `WARNING: The user site-packages directory is disabled`
- `error: can't create or remove files in install directory`

#### Option 1: Using venv (built-in)

```bash
# Create a virtual environment
python -m venv scicalc-env

# Activate the virtual environment
# On Linux/macOS:
source scicalc-env/bin/activate
# On Windows:
scicalc-env\Scripts\activate

# You should see (scicalc-env) in your prompt
```

#### Option 2: Using virtualenv

```bash
# Install virtualenv if not already installed
pip install virtualenv

# Create a virtual environment
virtualenv scicalc-env

# Activate it (same commands as above)
source scicalc-env/bin/activate  # Linux/macOS
scicalc-env\Scripts\activate     # Windows
```

#### Deactivating the Virtual Environment

When you're done working with scicalc:
```bash
deactivate
```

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

### Quick Start

```bash
# Run the REPL
python -m scicalc

# Or if installed via pip
scicalc

# Evaluate a single expression from command line
python -m scicalc "2 + 2 * 3"
```

### Example Usage

#### Basic Arithmetic
```
scicalc> 2 + 2
  = 4.0

scicalc> (5 + 3) * 2 - 10
  = 6.0

scicalc> 2 ** 10
  = 1024.0

scicalc> 17 % 5
  = 2.0
```

#### Trigonometry
```
scicalc> sin(pi / 2)
  = 1.0

scicalc> cos(0)
  = 1.0

scicalc> tan(pi / 4)
  = 0.9999999999999999

scicalc> atan2(1, 1)
  = 0.7853981633974483
```

#### Logarithms and Exponentials
```
scicalc> log(100)
  = 2.0

scicalc> ln(e)
  = 1.0

scicalc> log(1024, 2)
  = 10.0

scicalc> exp(1)
  = 2.718281828459045
```

#### Variables and Memory
```
scicalc> sqrt(2**2 + 3**2)
  = 3.605551275463989

scicalc> ans * 2
  = 7.211102550927978

scicalc> pi
  = 3.141592653589793
```

#### Complex Numbers
```
scicalc> sqrt(-1)
  = 1j

scicalc> magnitude(3+4j)
  = 5.0

scicalc> phase(1+1j)
  = 0.7853981633974483

scicalc> conjugate(3+4j)
  = (3-4j)
```

#### Interactive Features
```
scicalc> help
[Shows comprehensive help]

scicalc> vars
[Lists all defined variables]

scicalc> history
[Shows command history]

scicalc> clear
[Clears the screen]

scicalc> quit
Goodbye! 👋
```

### Graphing Functions

You can plot mathematical functions directly from Python:

```python
from scicalc.graphing import plot_function, plot_multiple

# Plot a single function
x, y = plot_function("sin(x)", x_range=(-10, 10))

# Plot multiple functions
plot_multiple(
    ["sin(x)", "cos(x)", "tan(x)"],
    x_range=(-3.14, 3.14),
    title="Trigonometric Functions",
    save_path="trig_functions.png"
)
```

## Development

### Setting Up Development Environment

It is **strongly recommended** to use a virtual environment for development to maintain clean dependency isolation.

```bash
# Clone the repository
git clone https://github.com/rafidka/scicalc.git
cd scicalc

# Create and activate a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Linux/macOS
# venv\Scripts\activate   # On Windows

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

## Available Functions

### Basic Math
| Function | Description | Example |
|----------|-------------|---------|
| `abs(x)` | Absolute value | `abs(-5)` → `5.0` |
| `sqrt(x)` | Square root (supports negative→complex) | `sqrt(16)` → `4.0` |
| `pow(x, y)` | Power (same as `x**y`) | `pow(2, 8)` → `256.0` |
| `min(...)` | Minimum of arguments | `min(3, 1, 4)` → `1` |
| `max(...)` | Maximum of arguments | `max(3, 1, 4)` → `4` |
| `round(x, n)` | Round to n decimals | `round(3.14159, 2)` → `3.14` |
| `floor(x)` | Round down | `floor(3.7)` → `3` |
| `ceil(x)` | Round up | `ceil(3.2)` → `4` |

### Trigonometry (radians)
| Function | Description | Example |
|----------|-------------|---------|
| `sin(x)` | Sine | `sin(pi/2)` → `1.0` |
| `cos(x)` | Cosine | `cos(0)` → `1.0` |
| `tan(x)` | Tangent | `tan(0)` → `0.0` |
| `asin(x)` | Arcsine | `asin(1)` → `1.5708` |
| `acos(x)` | Arccosine | `acos(1)` → `0.0` |
| `atan(x)` | Arctangent | `atan(1)` → `0.7854` |
| `atan2(y, x)` | 2-argument arctangent | `atan2(1, 1)` → `0.7854` |

### Hyperbolic Functions
| Function | Description | Example |
|----------|-------------|---------|
| `sinh(x)` | Hyperbolic sine | `sinh(0)` → `0.0` |
| `cosh(x)` | Hyperbolic cosine | `cosh(0)` → `1.0` |
| `tanh(x)` | Hyperbolic tangent | `tanh(0)` → `0.0` |

### Logarithms & Exponentials
| Function | Description | Example |
|----------|-------------|---------|
| `ln(x)` | Natural logarithm | `ln(e)` → `1.0` |
| `log(x)` | Base-10 logarithm | `log(100)` → `2.0` |
| `log(x, b)` | Logarithm base b | `log(8, 2)` → `3.0` |
| `log10(x)` | Base-10 logarithm | `log10(1000)` → `3.0` |
| `log2(x)` | Base-2 logarithm | `log2(256)` → `8.0` |
| `exp(x)` | Exponential (e^x) | `exp(1)` → `2.7183` |

### Complex Numbers
| Function | Description | Example |
|----------|-------------|---------|
| `magnitude(z)` | Absolute value/magnitude | `magnitude(3+4j)` → `5.0` |
| `phase(z)` | Phase angle in radians | `phase(1+1j)` → `0.7854` |
| `phase(z, deg)` | Phase in degrees if deg=1 | `phase(1+1j, 1)` → `45.0` |
| `conjugate(z)` | Complex conjugate | `conjugate(3+4j)` → `(3-4j)` |
| `to_polar(z)` | Convert to polar form | `to_polar(1+1j)` → `(1.414, 0.785)` |
| `from_polar(r, θ)` | Convert from polar | `from_polar(1, 3.14)` → `(-1+0j)` |

### Constants
| Constant | Value | Description |
|----------|-------|-------------|
| `pi` | 3.14159... | Pi (π) |
| `e` | 2.71828... | Euler's number |
| `tau` | 6.28318... | Tau (τ = 2π) |
| `ans` | - | Last calculation result |

## Roadmap

### Phase 1: Foundation ✅
- [x] Task 1: Project setup and structure
- [x] Task 2: Core parser and evaluator
- [x] Task 3: Mathematical functions (trigonometry, logarithms)

### Phase 2: Advanced Features ✅
- [x] Task 4: Complex numbers support
- [x] Task 5: Interactive REPL interface
- [x] Task 6: Graphing capabilities

### Phase 3: Polish 🚧
- [x] Task 7: Integration, documentation, and final testing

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

## Keyboard Shortcuts (REPL)

The enhanced REPL provides several keyboard shortcuts:

- **↑/↓**: Navigate command history
- **Tab**: Auto-complete functions, variables, and commands
- **Ctrl+C**: Interrupt current input (doesn't exit)
- **Ctrl+D**: Exit the calculator
- **Ctrl+L**: Clear screen (or use `clear` command)

## Error Handling

scicalc provides clear, helpful error messages:

```
scicalc> 1/0
  ✗ Error: Division by zero

scicalc> sin(x)
  ✗ Error: Undefined variable: x

scicalc> sqrt()
  ✗ Error: sqrt() takes exactly 1 argument (0 given)

scicalc> log(-1)
  ✗ Error: math domain error
```

## Tips & Tricks

1. **Use `ans` for chained calculations**:
   ```
   scicalc> 2 + 2
   = 4.0
   scicalc> ans * 10
   = 40.0
   ```

2. **Tab completion saves typing**:
   Press Tab after typing a few letters to autocomplete function names.

3. **Operator precedence follows PEMDAS**:
   ```
   scicalc> 2 + 3 * 4
   = 14.0  (not 20.0)
   ```

4. **Complex results from real operations**:
   ```
   scicalc> sqrt(-4)
   = 2j
   ```

5. **Check your variables**:
   ```
   scicalc> vars
   ```

## Troubleshooting

### Issue: "The user site-packages directory is disabled" or "can't create or remove files"

**Solution**: Use a virtual environment to avoid permission and isolation issues:
```bash
python -m venv scicalc-env
source scicalc-env/bin/activate  # Linux/macOS
# scicalc-env\Scripts\activate   # Windows
pip install -e .
```

This creates an isolated Python environment with its own packages, preventing conflicts with system Python packages.

### Issue: "No module named prompt_toolkit"

**Solution**: Install the optional dependencies:
```bash
pip install prompt-toolkit pygments
```

The calculator will fall back to a basic REPL if these aren't available.

### Issue: "No module named matplotlib"

**Solution**: Install matplotlib for graphing support:
```bash
pip install matplotlib
```

### Issue: Commands not found after installation

**Solution**: Make sure pip's bin directory is in your PATH, or use:
```bash
python -m scicalc
```

### Issue: "Division by zero" for `tan(pi/2)`

**Explanation**: Due to floating-point precision, `tan(pi/2)` doesn't exactly equal ∞. Use a value very close to π/2 for expected behavior, or check the result is very large.

## Advanced Usage

### Using scicalc as a Library

```python
from scicalc.evaluator import Evaluator, calculate

# Quick calculation
result = calculate("2 + 2 * 3")  # Returns 8.0

# Using an evaluator with custom variables
evaluator = Evaluator()
evaluator.set_variable('x', 10)
result = calculate("x**2 + 2*x + 1", evaluator)  # Returns 121.0

# Access last result
print(evaluator.last_result)
```

### Custom Graphing

```python
from scicalc.graphing import Plotter
from scicalc.evaluator import Evaluator

# Create a plotter with custom evaluator
evaluator = Evaluator()
evaluator.set_variable('a', 2)

plotter = Plotter(evaluator=evaluator)
x, y = plotter.plot_function(
    "a*sin(x)",  # Will use a=2 from evaluator
    x_range=(-10, 10),
    label="2·sin(x)",
    color="blue",
    linewidth=2.5
)

# Save the plot
plotter.save_plot("output.png", dpi=300)
```

## Support

If you encounter any issues or have questions, please [open an issue](https://github.com/rafidka/scicalc/issues) on GitHub.

## Authors

- scicalc contributors

## Changelog

### v0.1.0 (2024)
- ✨ Initial release with full feature set
- ✅ Complete expression parser with operator precedence
- ✅ Comprehensive mathematical functions (trig, log, complex)
- ✅ Enhanced REPL with syntax highlighting and completion
- ✅ Function plotting with matplotlib
- ✅ Variable storage and `ans` support
- ✅ Comprehensive test suite with >80% coverage

---

**Note**: This is an educational project. While we strive for accuracy, always verify critical calculations with other tools.
