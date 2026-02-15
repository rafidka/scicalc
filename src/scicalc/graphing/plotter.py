"""
Function plotting with matplotlib.

This module provides functionality for plotting mathematical functions
using matplotlib, supporting multiple functions, customizable ranges,
and export capabilities.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import List, Tuple, Union, Optional, Callable
from ..parser import Parser
from ..evaluator import Evaluator


class Plotter:
    """
    Handles plotting of mathematical functions.

    Supports:
    - Single and multiple function plots
    - Customizable x-axis ranges
    - Export to PNG/PDF
    - Various styling options
    """

    def __init__(self, evaluator: Optional[Evaluator] = None):
        """
        Initialize the plotter.

        Args:
            evaluator: Optional evaluator instance for function evaluation
        """
        self.evaluator = evaluator or Evaluator()

    def plot_function(
        self,
        expression: str,
        x_range: Tuple[float, float] = (-10, 10),
        num_points: int = 1000,
        label: Optional[str] = None,
        color: Optional[str] = None,
        linestyle: str = '-',
        linewidth: float = 2.0,
        show: bool = True,
        **kwargs
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Plot a single mathematical function.

        Args:
            expression: Mathematical expression to plot (e.g., "sin(x)")
            x_range: Tuple of (min, max) for x-axis
            num_points: Number of points to evaluate
            label: Label for the function in legend
            color: Line color
            linestyle: Line style ('-', '--', '-.', ':')
            linewidth: Width of the line
            show: Whether to display the plot immediately
            **kwargs: Additional matplotlib plot arguments

        Returns:
            Tuple of (x_values, y_values)

        Raises:
            ValueError: If expression is invalid or x_range is invalid

        Example:
            >>> plotter = Plotter()
            >>> x, y = plotter.plot_function("sin(x)", x_range=(-10, 10))
        """
        if x_range[0] >= x_range[1]:
            raise ValueError(f"Invalid x_range: {x_range}. Min must be less than max.")

        # Generate x values
        x_values = np.linspace(x_range[0], x_range[1], num_points)
        y_values = []

        # Parse expression once
        parser = Parser(expression)
        ast = parser.parse()

        # Evaluate for each x value
        for x in x_values:
            self.evaluator.set_variable('x', float(x))
            try:
                y = self.evaluator.evaluate(ast)
                # Handle complex results by taking real part
                if isinstance(y, complex):
                    y = y.real
                y_values.append(y)
            except Exception as e:
                # Use NaN for undefined points
                y_values.append(np.nan)

        y_values = np.array(y_values)

        # Plot
        plot_kwargs = {
            'label': label or expression,
            'linewidth': linewidth,
            'linestyle': linestyle,
        }
        if color:
            plot_kwargs['color'] = color
        plot_kwargs.update(kwargs)

        plt.plot(x_values, y_values, **plot_kwargs)
        plt.grid(True, alpha=0.3)
        plt.xlabel('x')
        plt.ylabel('y')
        plt.legend()

        if show:
            plt.show()

        return x_values, y_values

    def plot_multiple(
        self,
        expressions: List[str],
        x_range: Tuple[float, float] = (-10, 10),
        num_points: int = 1000,
        labels: Optional[List[str]] = None,
        colors: Optional[List[str]] = None,
        title: Optional[str] = None,
        save_path: Optional[str] = None,
        show: bool = True,
        **kwargs
    ) -> List[Tuple[np.ndarray, np.ndarray]]:
        """
        Plot multiple functions on the same axes.

        Args:
            expressions: List of mathematical expressions to plot
            x_range: Tuple of (min, max) for x-axis
            num_points: Number of points to evaluate
            labels: Optional list of labels for each function
            colors: Optional list of colors for each function
            title: Optional title for the plot
            save_path: Optional path to save the plot (PNG/PDF)
            show: Whether to display the plot
            **kwargs: Additional matplotlib arguments

        Returns:
            List of (x_values, y_values) tuples for each function

        Example:
            >>> plotter = Plotter()
            >>> results = plotter.plot_multiple(
            ...     ["sin(x)", "cos(x)", "tan(x)"],
            ...     x_range=(-3.14, 3.14)
            ... )
        """
        if not expressions:
            raise ValueError("At least one expression must be provided")

        results = []

        # Create figure
        plt.figure(figsize=(10, 6))

        # Plot each function
        for i, expr in enumerate(expressions):
            label = labels[i] if labels and i < len(labels) else expr
            color = colors[i] if colors and i < len(colors) else None

            x, y = self.plot_function(
                expr,
                x_range=x_range,
                num_points=num_points,
                label=label,
                color=color,
                show=False,
                **kwargs
            )
            results.append((x, y))

        # Add title and styling
        if title:
            plt.title(title)
        else:
            plt.title("Function Plots")

        plt.grid(True, alpha=0.3)
        plt.xlabel('x')
        plt.ylabel('y')
        plt.legend()
        plt.tight_layout()

        # Save if requested
        if save_path:
            self.save_plot(save_path)

        # Show if requested
        if show:
            plt.show()
        else:
            plt.close()

        return results

    def save_plot(self, filepath: str, dpi: int = 300, **kwargs):
        """
        Save the current plot to a file.

        Args:
            filepath: Path to save the file (extension determines format)
            dpi: Resolution in dots per inch
            **kwargs: Additional matplotlib savefig arguments

        Supported formats: PNG, PDF, SVG, EPS

        Example:
            >>> plotter.save_plot("output.png")
            >>> plotter.save_plot("output.pdf", dpi=600)
        """
        plt.savefig(filepath, dpi=dpi, bbox_inches='tight', **kwargs)

    def clear(self):
        """Clear the current plot."""
        plt.clf()

    def close(self):
        """Close the current plot window."""
        plt.close()


def plot_function(
    expression: str,
    x_range: Tuple[float, float] = (-10, 10),
    num_points: int = 1000,
    show: bool = True,
    **kwargs
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Convenience function to plot a single mathematical function.

    Args:
        expression: Mathematical expression to plot
        x_range: Tuple of (min, max) for x-axis
        num_points: Number of points to evaluate
        show: Whether to display the plot
        **kwargs: Additional plotting arguments

    Returns:
        Tuple of (x_values, y_values)

    Example:
        >>> from scicalc.graphing import plot_function
        >>> x, y = plot_function("x**2 - 4", x_range=(-5, 5))
    """
    plotter = Plotter()
    return plotter.plot_function(
        expression, x_range=x_range, num_points=num_points, show=show, **kwargs
    )


def plot_multiple(
    expressions: List[str],
    x_range: Tuple[float, float] = (-10, 10),
    labels: Optional[List[str]] = None,
    title: Optional[str] = None,
    save_path: Optional[str] = None,
    show: bool = True,
    **kwargs
) -> List[Tuple[np.ndarray, np.ndarray]]:
    """
    Convenience function to plot multiple functions.

    Args:
        expressions: List of mathematical expressions
        x_range: Tuple of (min, max) for x-axis
        labels: Optional labels for each function
        title: Optional plot title
        save_path: Optional path to save the plot
        show: Whether to display the plot
        **kwargs: Additional plotting arguments

    Returns:
        List of (x_values, y_values) tuples

    Example:
        >>> from scicalc.graphing import plot_multiple
        >>> plot_multiple(
        ...     ["sin(x)", "cos(x)"],
        ...     x_range=(-6.28, 6.28),
        ...     title="Trigonometric Functions"
        ... )
    """
    plotter = Plotter()
    return plotter.plot_multiple(
        expressions,
        x_range=x_range,
        labels=labels,
        title=title,
        save_path=save_path,
        show=show,
        **kwargs
    )


__all__ = ['Plotter', 'plot_function', 'plot_multiple']
