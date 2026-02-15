"""
Graphing Examples for scicalc

This file demonstrates how to use the graphing capabilities of scicalc
to plot mathematical functions.
"""

from scicalc.graphing import Plotter, plot_function, plot_multiple
from scicalc.evaluator import Evaluator


def example_1_simple_plot():
    """Example 1: Plot a simple function"""
    print("Example 1: Plotting y = x²")
    print("-" * 50)

    x, y = plot_function("x**2", x_range=(-5, 5))
    print(f"Plotted {len(x)} points")
    print()


def example_2_trigonometric():
    """Example 2: Plot trigonometric functions"""
    print("Example 2: Plotting sin(x) and cos(x)")
    print("-" * 50)

    plot_multiple(
        ["sin(x)", "cos(x)"],
        x_range=(-6.28, 6.28),  # Approximately -2π to 2π
        title="Trigonometric Functions",
        labels=["Sine", "Cosine"],
        colors=["blue", "red"]
    )
    print()


def example_3_polynomial():
    """Example 3: Compare polynomials"""
    print("Example 3: Comparing polynomial functions")
    print("-" * 50)

    plot_multiple(
        ["x", "x**2", "x**3"],
        x_range=(-3, 3),
        title="Polynomial Functions",
        labels=["Linear", "Quadratic", "Cubic"],
        colors=["green", "blue", "red"]
    )
    print()


def example_4_exponential_log():
    """Example 4: Exponential and logarithmic functions"""
    print("Example 4: Exponential and logarithmic functions")
    print("-" * 50)

    plot_multiple(
        ["exp(x)", "ln(x)"],
        x_range=(-2, 5),
        title="Exponential and Natural Logarithm",
        labels=["e^x", "ln(x)"],
        colors=["purple", "orange"]
    )
    print()


def example_5_with_evaluator():
    """Example 5: Using custom variables with evaluator"""
    print("Example 5: Plotting with custom variables")
    print("-" * 50)

    # Create evaluator with custom variables
    evaluator = Evaluator()
    evaluator.set_variable('a', 2)
    evaluator.set_variable('b', -3)
    evaluator.set_variable('c', 1)

    # Create plotter with the evaluator
    plotter = Plotter(evaluator)

    # Plot y = ax² + bx + c
    plotter.plot_function(
        "a*x**2 + b*x + c",
        x_range=(-5, 5),
        label=f"y = {evaluator.get_variable('a')}x² + {evaluator.get_variable('b')}x + {evaluator.get_variable('c')}",
        color="green",
        show=True
    )
    print()


def example_6_save_to_file():
    """Example 6: Save plot to file"""
    print("Example 6: Saving plot to file")
    print("-" * 50)

    import tempfile
    import os

    # Create temporary file
    temp_dir = tempfile.gettempdir()
    filepath = os.path.join(temp_dir, "scicalc_plot.png")

    # Plot and save
    plot_multiple(
        ["sin(x)", "cos(x)", "tan(x)"],
        x_range=(-3.14, 3.14),
        title="Trigonometric Functions",
        save_path=filepath,
        show=False  # Don't show, just save
    )

    print(f"Plot saved to: {filepath}")
    print(f"File size: {os.path.getsize(filepath)} bytes")
    print()


def example_7_advanced_styling():
    """Example 7: Advanced styling options"""
    print("Example 7: Advanced styling")
    print("-" * 50)

    plotter = Plotter()

    # Create a figure with multiple plots using different styles
    plotter.plot_function(
        "sin(x)",
        x_range=(0, 12.56),  # 0 to 4π
        label="Solid line",
        color="blue",
        linestyle="-",
        linewidth=2,
        show=False
    )

    plotter.plot_function(
        "cos(x)",
        x_range=(0, 12.56),
        label="Dashed line",
        color="red",
        linestyle="--",
        linewidth=2,
        show=False
    )

    plotter.plot_function(
        "sin(x) * exp(-x/10)",
        x_range=(0, 12.56),
        label="Damped sine",
        color="green",
        linestyle="-.",
        linewidth=3,
        show=True
    )
    print()


def example_8_complex_expression():
    """Example 8: Complex mathematical expressions"""
    print("Example 8: Complex expressions")
    print("-" * 50)

    expressions = [
        "sin(x) + cos(2*x)",
        "exp(-x**2/10) * cos(x)",
        "x * sin(1/x)"  # Will have discontinuity at x=0
    ]

    plot_multiple(
        expressions,
        x_range=(-10, 10),
        title="Complex Mathematical Expressions",
        labels=["sin(x) + cos(2x)", "Gaussian × cos(x)", "x·sin(1/x)"]
    )
    print()


def example_9_with_constants():
    """Example 9: Using mathematical constants"""
    print("Example 9: Using constants (pi, e)")
    print("-" * 50)

    # Pi and e are automatically available
    plot_function(
        "sin(pi * x)",
        x_range=(-2, 2),
        label="sin(πx)",
        show=True
    )
    print()


def example_10_repl_usage():
    """Example 10: How to use in REPL"""
    print("Example 10: Using plot command in REPL")
    print("-" * 50)
    print("""
To use plotting in the REPL, start scicalc and use the plot command:

    $ scicalc
    scicalc> plot sin(x)

Plot multiple functions:
    scicalc> plot sin(x), cos(x)

Plot with custom range:
    scicalc> plot x**2 [-5,5]
    scicalc> plot sin(x), cos(x) [-10,10]

You can use any expression that works in the calculator:
    scicalc> plot 2*x + 3
    scicalc> plot exp(x), ln(x) [0.1,5]
    scicalc> plot sin(x)**2, cos(x)**2 [0,6.28]
""")


def run_all_examples():
    """Run all examples"""
    print("=" * 70)
    print("SCICALC GRAPHING EXAMPLES")
    print("=" * 70)
    print()

    examples = [
        example_1_simple_plot,
        example_2_trigonometric,
        example_3_polynomial,
        example_4_exponential_log,
        example_5_with_evaluator,
        example_6_save_to_file,
        example_7_advanced_styling,
        example_8_complex_expression,
        example_9_with_constants,
        example_10_repl_usage,
    ]

    for i, example in enumerate(examples, 1):
        example()
        if i < len(examples):
            input("Press Enter to continue to next example...")
            print("\n")


if __name__ == "__main__":
    # You can run individual examples or all at once
    import sys

    if len(sys.argv) > 1:
        example_num = int(sys.argv[1])
        examples = [
            example_1_simple_plot,
            example_2_trigonometric,
            example_3_polynomial,
            example_4_exponential_log,
            example_5_with_evaluator,
            example_6_save_to_file,
            example_7_advanced_styling,
            example_8_complex_expression,
            example_9_with_constants,
            example_10_repl_usage,
        ]
        if 1 <= example_num <= len(examples):
            examples[example_num - 1]()
        else:
            print(f"Example {example_num} not found. Valid range: 1-{len(examples)}")
    else:
        run_all_examples()
