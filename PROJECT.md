# scicalc - Scientific Calculator REPL

## Project Overview

scicalc is a command-line scientific calculator with REPL (Read-Eval-Print Loop) interface designed for students. It provides comprehensive mathematical capabilities including basic arithmetic, trigonometric functions, logarithms, exponentials, complex numbers, and graphing functionality.

## Tech Stack

- **Language**: Python 3.9+
- **Key Libraries**:
  - `numpy` - numerical computations
  - `matplotlib` - graphing capabilities
  - `sympy` - symbolic mathematics (optional)
  - `prompt_toolkit` - enhanced REPL interface

## Target Audience

Students who need a powerful, easy-to-use scientific calculator for mathematics, physics, chemistry, and engineering coursework.

## Core Features

### 1. Basic Arithmetic Operations
- Addition, subtraction, multiplication, division
- Exponentiation and modulo operations
- Order of operations (PEMDAS)
- Parentheses support

### 2. Trigonometric Functions
- sin, cos, tan
- asin, acos, atan, atan2
- sinh, cosh, tanh (hyperbolic functions)
- Degree and radian mode support

### 3. Logarithms and Exponentials
- Natural logarithm (ln)
- Base-10 logarithm (log)
- Custom base logarithm (log_b)
- Exponential function (exp)
- Power function

### 4. Complex Numbers
- Complex number input (a + bj format)
- Complex arithmetic operations
- Magnitude, phase, conjugate
- Polar/rectangular conversion

### 5. Graphing Capabilities
- Plot mathematical functions
- Support for multiple functions on same plot
- Customizable ranges
- Export graphs to files

### 6. REPL Features
- Interactive command-line interface
- Command history
- Syntax highlighting
- Auto-completion
- Help system
- Variable storage (ans, custom variables)

## Project Structure

```
scicalc/
├── README.md
├── PROJECT.md
├── pyproject.toml
├── requirements.txt
├── src/
│   └── scicalc/
│       ├── __init__.py
│       ├── __main__.py
│       ├── repl.py
│       ├── parser.py
│       ├── evaluator.py
│       ├── functions/
│       │   ├── __init__.py
│       │   ├── arithmetic.py
│       │   ├── trigonometric.py
│       │   ├── logarithmic.py
│       │   └── complex_ops.py
│       ├── graphing/
│       │   ├── __init__.py
│       │   └── plotter.py
│       └── utils/
│           ├── __init__.py
│           └── helpers.py
└── tests/
    ├── __init__.py
    ├── test_arithmetic.py
    ├── test_trigonometric.py
    ├── test_logarithmic.py
    ├── test_complex.py
    └── test_graphing.py
```

## Tasks Breakdown

### Task 1: Project Setup and Foundation
- Initialize Python project structure
- Set up pyproject.toml with dependencies
- Create basic package structure
- Set up testing framework (pytest)
- Create README.md with installation and usage instructions

### Task 2: Core Parser and Evaluator
- Implement expression parser
- Handle operator precedence
- Support parentheses
- Implement basic arithmetic operations
- Create evaluator engine
- Add variable storage system

### Task 3: Mathematical Functions - Part 1
- Implement trigonometric functions (sin, cos, tan, etc.)
- Add degree/radian mode support
- Implement logarithmic functions (ln, log, log_b)
- Implement exponential functions
- Add comprehensive unit tests

### Task 4: Complex Numbers Support
- Implement complex number parsing
- Add complex arithmetic operations
- Implement complex math functions (magnitude, phase, conjugate)
- Add polar/rectangular conversion
- Create unit tests for complex operations

### Task 5: REPL Interface
- Implement interactive REPL using prompt_toolkit
- Add command history
- Implement syntax highlighting
- Add auto-completion for functions
- Create help system
- Add special commands (quit, clear, mode, etc.)

### Task 6: Graphing Capabilities
- Implement function plotting with matplotlib
- Support multiple functions on same plot
- Add customizable x-axis ranges
- Implement graph export functionality
- Add graph command in REPL
- Create graphing examples and tests

### Task 7: Integration and Polish
- Integrate all components
- Add comprehensive error handling
- Improve user experience (better error messages)
- Write documentation
- Create example gallery
- Final testing and bug fixes

## Success Criteria

- [ ] All basic arithmetic operations work correctly
- [ ] Trigonometric functions work in both degree and radian modes
- [ ] Logarithmic and exponential functions are accurate
- [ ] Complex numbers are fully supported
- [ ] Graphing produces clear, accurate plots
- [ ] REPL is user-friendly with good error messages
- [ ] Test coverage is > 80%
- [ ] Documentation is complete and clear
- [ ] Package can be installed via pip

## Timeline Estimate

- **Task 1**: 2-3 hours
- **Task 2**: 4-6 hours
- **Task 3**: 4-5 hours
- **Task 4**: 3-4 hours
- **Task 5**: 5-6 hours
- **Task 6**: 4-5 hours
- **Task 7**: 3-4 hours

**Total**: ~25-33 hours

## Getting Started

After cloning the repository:

```bash
# Install in development mode
pip install -e .

# Run the calculator
python -m scicalc

# Run tests
pytest
```

## Example Usage

```
scicalc> 2 + 2
4

scicalc> sin(30)  # in degrees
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
