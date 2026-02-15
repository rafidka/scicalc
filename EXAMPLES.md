# scicalc Examples

This document provides comprehensive examples of using scicalc for various mathematical tasks.

## Table of Contents
- [Basic Arithmetic](#basic-arithmetic)
- [Trigonometry](#trigonometry)
- [Logarithms and Exponentials](#logarithms-and-exponentials)
- [Complex Numbers](#complex-numbers)
- [Function Plotting](#function-plotting)
- [Advanced Examples](#advanced-examples)

---

## Basic Arithmetic

### Simple Calculations
```
scicalc> 2 + 2
  = 4.0

scicalc> 10 - 3
  = 7.0

scicalc> 4 * 5
  = 20.0

scicalc> 15 / 3
  = 5.0
```

### Order of Operations (PEMDAS)
```
scicalc> 2 + 3 * 4
  = 14.0

scicalc> (2 + 3) * 4
  = 20.0

scicalc> 10 / 2 + 3
  = 8.0

scicalc> 10 / (2 + 3)
  = 2.0
```

### Exponentiation and Modulo
```
scicalc> 2 ** 8
  = 256.0

scicalc> 3 ** 0.5
  = 1.7320508075688772

scicalc> 17 % 5
  = 2.0

scicalc> 2 ** 3 ** 2
  = 512.0
```

### Using ans for Chained Calculations
```
scicalc> 5 * 5
  = 25.0

scicalc> ans + 10
  = 35.0

scicalc> ans / 7
  = 5.0
```

---

## Trigonometry

### Basic Trigonometric Functions (Radians)
```
scicalc> sin(0)
  = 0.0

scicalc> sin(pi / 2)
  = 1.0

scicalc> cos(0)
  = 1.0

scicalc> cos(pi)
  = -1.0

scicalc> tan(0)
  = 0.0

scicalc> tan(pi / 4)
  = 0.9999999999999999
```

### Inverse Trigonometric Functions
```
scicalc> asin(0.5)
  = 0.5235987755982989

scicalc> acos(0.5)
  = 1.0471975511965979

scicalc> atan(1)
  = 0.7853981633974483

scicalc> atan2(1, 1)
  = 0.7853981633974483
```

### Hyperbolic Functions
```
scicalc> sinh(0)
  = 0.0

scicalc> cosh(0)
  = 1.0

scicalc> tanh(1)
  = 0.7615941559557649
```

### Converting Degrees to Radians
```
scicalc> sin(30 * pi / 180)
  = 0.49999999999999994

scicalc> cos(60 * pi / 180)
  = 0.5000000000000001

scicalc> tan(45 * pi / 180)
  = 0.9999999999999999
```

---

## Logarithms and Exponentials

### Natural Logarithm
```
scicalc> ln(1)
  = 0.0

scicalc> ln(e)
  = 1.0

scicalc> ln(2.718281828459045)
  = 1.0
```

### Common Logarithm (Base 10)
```
scicalc> log(10)
  = 1.0

scicalc> log(100)
  = 2.0

scicalc> log(1000)
  = 3.0
```

### Logarithm with Custom Base
```
scicalc> log(8, 2)
  = 3.0

scicalc> log(81, 3)
  = 4.0

scicalc> log(1024, 2)
  = 10.0
```

### Exponential Function
```
scicalc> exp(0)
  = 1.0

scicalc> exp(1)
  = 2.718281828459045

scicalc> exp(2)
  = 7.38905609893065
```

### Specialized Logarithms
```
scicalc> log2(256)
  = 8.0

scicalc> log10(1000000)
  = 6.0
```

---

## Complex Numbers

### Creating Complex Numbers
```
scicalc> sqrt(-1)
  = 1j

scicalc> sqrt(-4)
  = 2j

scicalc> sqrt(-16)
  = 4j
```

### Complex Number Operations
```
scicalc> magnitude(3+4j)
  = 5.0

scicalc> magnitude(5+12j)
  = 13.0

scicalc> phase(1+1j)
  = 0.7853981633974483

scicalc> phase(1+1j, 1)
  = 45.0

scicalc> conjugate(3+4j)
  = (3-4j)

scicalc> conjugate(2-5j)
  = (2+5j)
```

### Polar Conversions
```
scicalc> to_polar(1+1j)
  = (1.4142135623730951, 0.7853981633974483)

scicalc> to_polar(3+4j)
  = (5.0, 0.9272952180016122)

scicalc> from_polar(5, 0.9272952180016122)
  = (3.0000000000000004+3.9999999999999996j)
```

---

## Function Plotting

### Plotting a Single Function

```python
from scicalc.graphing import plot_function

# Simple quadratic
x, y = plot_function("x**2", x_range=(-5, 5))

# Sine wave
x, y = plot_function("sin(x)", x_range=(-10, 10))

# More complex expression
x, y = plot_function("2*x**2 + 3*x - 1", x_range=(-5, 5))
```

### Plotting Multiple Functions

```python
from scicalc.graphing import plot_multiple

# Trigonometric functions
plot_multiple(
    ["sin(x)", "cos(x)", "tan(x)"],
    x_range=(-3.14, 3.14),
    labels=["Sine", "Cosine", "Tangent"],
    title="Trigonometric Functions"
)

# Polynomial comparison
plot_multiple(
    ["x", "x**2", "x**3"],
    x_range=(-2, 2),
    labels=["Linear", "Quadratic", "Cubic"],
    colors=["blue", "green", "red"],
    title="Polynomial Functions"
)
```

### Saving Plots

```python
from scicalc.graphing import plot_multiple

# Save as PNG
plot_multiple(
    ["sin(x)", "cos(x)"],
    x_range=(-6.28, 6.28),
    save_path="trig_functions.png",
    show=False
)

# Save as PDF (high resolution)
plot_multiple(
    ["exp(x)", "log(x)"],
    x_range=(0.1, 3),
    save_path="exp_log.pdf",
    show=False
)
```

### Custom Plotting with Plotter Class

```python
from scicalc.graphing import Plotter
from scicalc.evaluator import Evaluator

# Create plotter with custom evaluator
evaluator = Evaluator()
evaluator.set_variable('a', 2)
evaluator.set_variable('b', 3)

plotter = Plotter(evaluator=evaluator)

# Plot function using custom variables
x, y = plotter.plot_function(
    "a*x + b",  # Will plot y = 2x + 3
    x_range=(-5, 5),
    label="Linear function",
    color="purple",
    linestyle="--",
    linewidth=2.5,
    show=True
)

# Save the plot
plotter.save_plot("custom_plot.png", dpi=300)
```

---

## Advanced Examples

### Physics: Projectile Motion

Calculate the trajectory of a projectile:
```
scicalc> 9.8
  = 9.8

# Initial velocity
scicalc> 20
  = 20.0

# Launch angle (45 degrees)
scicalc> 45 * pi / 180
  = 0.7853981633974483

# Horizontal velocity component
scicalc> 20 * cos(ans)
  = 14.142135623730951

# Vertical velocity component
scicalc> 20 * sin(0.7853981633974483)
  = 14.142135623730951

# Maximum height: v²/(2g)
scicalc> (14.142135623730951 ** 2) / (2 * 9.8)
  = 10.204081632653062
```

### Chemistry: pH Calculations

```
scicalc> log(0.001)
  = -3.0

# pH = -log[H+]
scicalc> -log(1.0e-7)
  = 7.0

# [H+] from pH
scicalc> 10 ** (-5.5)
  = 3.1622776601683795e-06
```

### Engineering: RMS Voltage

Calculate RMS voltage from peak voltage:
```
scicalc> 170 / sqrt(2)
  = 120.20815280171307
```

### Mathematics: Pythagorean Theorem

```
scicalc> sqrt(3**2 + 4**2)
  = 5.0

scicalc> sqrt(5**2 + 12**2)
  = 13.0

scicalc> sqrt(8**2 + 15**2)
  = 17.0
```

### Statistics: Standard Deviation (Manual)

For values: 2, 4, 4, 4, 5, 5, 7, 9
```
# Mean
scicalc> (2 + 4 + 4 + 4 + 5 + 5 + 7 + 9) / 8
  = 5.0

# Variance (simplified calculation)
scicalc> ((2-5)**2 + (4-5)**2 + (4-5)**2 + (4-5)**2 + (5-5)**2 + (5-5)**2 + (7-5)**2 + (9-5)**2) / 8
  = 4.0

# Standard deviation
scicalc> sqrt(ans)
  = 2.0
```

### Electrical Engineering: Impedance

Calculate impedance Z = √(R² + X²) for R=30Ω, X=40Ω:
```
scicalc> sqrt(30**2 + 40**2)
  = 50.0

# Phase angle
scicalc> atan(40/30)
  = 0.9272952180016122

# Convert to degrees
scicalc> atan(40/30) * 180 / pi
  = 53.13010235415598
```

### Finance: Compound Interest

Calculate compound interest: A = P(1 + r)^t
```
# Principal: $1000, Rate: 5%, Time: 10 years
scicalc> 1000 * (1 + 0.05) ** 10
  = 1628.8946267774416

# Interest earned
scicalc> ans - 1000
  = 628.8946267774416
```

### Geometry: Circle Properties

```
# Area of circle with radius 5
scicalc> pi * 5**2
  = 78.53981633974483

# Circumference
scicalc> 2 * pi * 5
  = 31.41592653589793

# Arc length (60 degrees = pi/3 radians)
scicalc> 5 * (pi / 3)
  = 5.235987755982989
```

---

## Tips for Complex Calculations

1. **Use parentheses liberally** to ensure correct order of operations
2. **Store intermediate results** using `ans` for multi-step calculations
3. **Use constants** like `pi`, `e`, and `tau` for precise values
4. **Tab completion** helps discover available functions
5. **Check `vars`** to see all defined variables and constants
6. **Use `help`** in the REPL for quick reference

---

## Using scicalc as a Python Library

### Basic Integration

```python
from scicalc.evaluator import calculate

# Simple calculations
result = calculate("2 + 2 * 3")
print(result)  # 8.0

# With variables
from scicalc.evaluator import Evaluator
evaluator = Evaluator()
evaluator.set_variable('x', 10)
result = calculate("x**2 + 2*x + 1", evaluator)
print(result)  # 121.0
```

### Building a Custom Calculator

```python
from scicalc.evaluator import Evaluator
from scicalc.parser import Parser

class CustomCalculator:
    def __init__(self):
        self.evaluator = Evaluator()
        self.history = []

    def calculate(self, expression):
        try:
            parser = Parser(expression)
            ast = parser.parse()
            result = self.evaluator.evaluate(ast)
            self.history.append((expression, result))
            return result
        except Exception as e:
            return f"Error: {e}"

    def get_history(self):
        return self.history

# Usage
calc = CustomCalculator()
print(calc.calculate("2 + 2"))  # 4.0
print(calc.calculate("ans * 10"))  # 40.0
print(calc.get_history())
```

---

For more examples and documentation, visit: https://github.com/rafidka/scicalc
