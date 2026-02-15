# Graphing Examples

This directory contains examples demonstrating how to use the graphing capabilities of scicalc.

## Running the Examples

### Run all examples interactively:
```bash
python examples/graphing_examples.py
```

### Run a specific example:
```bash
python examples/graphing_examples.py 1    # Run Example 1
python examples/graphing_examples.py 2    # Run Example 2
# etc...
```

## Example List

1. **Simple Plot** - Plot a basic function (y = x²)
2. **Trigonometric Functions** - Plot sin(x) and cos(x)
3. **Polynomial Functions** - Compare linear, quadratic, and cubic functions
4. **Exponential and Logarithmic** - Plot exp(x) and ln(x)
5. **Custom Variables** - Use evaluator variables in plots
6. **Save to File** - Export plots to PNG/PDF files
7. **Advanced Styling** - Different line styles, colors, and widths
8. **Complex Expressions** - Plot complex mathematical expressions
9. **Mathematical Constants** - Using pi, e, and tau in plots
10. **REPL Usage** - How to use the plot command in the REPL

## Using Graphing in REPL

Start the calculator:
```bash
scicalc
```

Then use the `plot` command:

```
scicalc> plot sin(x)
scicalc> plot sin(x), cos(x)
scicalc> plot x**2 [-5,5]
scicalc> plot sin(x), cos(x) [-10,10]
```

## Using Graphing Programmatically

```python
from scicalc.graphing import plot_function, plot_multiple

# Plot a single function
x, y = plot_function("x**2", x_range=(-5, 5))

# Plot multiple functions
plot_multiple(
    ["sin(x)", "cos(x)"],
    x_range=(-6.28, 6.28),
    title="Trigonometric Functions",
    labels=["Sine", "Cosine"],
    colors=["blue", "red"]
)

# Save to file
plot_multiple(
    ["sin(x)", "cos(x)"],
    save_path="output.png",
    show=False  # Don't display, just save
)
```

## Plotter Class

For more control, use the `Plotter` class:

```python
from scicalc.graphing import Plotter
from scicalc.evaluator import Evaluator

# Create plotter with custom evaluator
evaluator = Evaluator()
evaluator.set_variable('a', 2)
plotter = Plotter(evaluator)

# Plot with custom variables
plotter.plot_function("a*x**2", x_range=(-5, 5))
```

## Features

- **Multiple functions** on the same plot
- **Customizable ranges** for x-axis
- **Export** to PNG, PDF, SVG, EPS formats
- **Styling options**: colors, line styles, line widths, labels
- **Automatic handling** of undefined points (uses NaN)
- **Integration** with evaluator for custom variables
- **Mathematical constants**: pi, e, tau automatically available

## Tips

- Use appropriate x-ranges to avoid plotting undefined regions
- For functions like log(x), start the range at a positive value
- The plotter handles complex results by taking the real part
- Undefined points (like tan(90°)) are shown as gaps in the plot
