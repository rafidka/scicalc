# scicalc - Scientific Calculator REPL

[![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A powerful, user-friendly command-line scientific calculator with REPL (Read-Eval-Print Loop) interface, designed specifically for students in mathematics, physics, chemistry, and engineering.

## Features

### Current Features (v0.1.0)
- ✅ Project structure and development environment
- 🚧 Core features in development

### Planned Features
- **Basic Arithmetic**: Addition, subtraction, multiplication, division, exponentiation, modulo
- **Trigonometric Functions**: sin, cos, tan, asin, acos, atan, atan2, and hyperbolic variants
- **Logarithms & Exponentials**: ln, log, log_b, exp
- **Complex Numbers**: Full support for complex arithmetic and operations
- **Graphing**: Plot functions with matplotlib, export graphs
- **Interactive REPL**: Command history, syntax highlighting, auto-completion
- **Variable Storage**: Store and reuse calculations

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

### Example Usage (Coming in Future Releases)

```
scicalc> 2 + 2
4

scicalc> sin(30)  # degrees by default
0.5

scicalc> log(100)
2.0

scicalc> z = 3 + 4j
scicalc> abs(z)
5.0

scicalc> plot sin(x), cos(x) from -pi to pi
[Opens graph window]

scicalc> help
[Shows available commands and functions]

scicalc> quit
```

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

### Phase 1: Foundation (Current)
- [x] Task 1: Project setup and structure
- [ ] Task 2: Core parser and evaluator
- [ ] Task 3: Mathematical functions (trigonometry, logarithms)

### Phase 2: Advanced Features
- [ ] Task 4: Complex numbers support
- [ ] Task 5: Interactive REPL interface
- [ ] Task 6: Graphing capabilities

### Phase 3: Polish
- [ ] Task 7: Integration, documentation, and final testing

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
