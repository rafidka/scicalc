"""
Tests for graphing capabilities.

Tests all functionality in src/scicalc/graphing/plotter.py
"""

import pytest
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for testing
import matplotlib.pyplot as plt
from scicalc.graphing import Plotter, plot_function, plot_multiple
from scicalc.evaluator import Evaluator


class TestPlotter:
    """Tests for Plotter class."""

    def setup_method(self):
        """Set up test fixtures."""
        self.plotter = Plotter()
        plt.clf()  # Clear any existing plots

    def teardown_method(self):
        """Clean up after tests."""
        plt.close('all')

    def test_plotter_initialization(self):
        """Test Plotter can be initialized."""
        plotter = Plotter()
        assert plotter.evaluator is not None

    def test_plotter_with_custom_evaluator(self):
        """Test Plotter with custom evaluator."""
        evaluator = Evaluator()
        evaluator.set_variable('a', 5)
        plotter = Plotter(evaluator=evaluator)
        assert plotter.evaluator.get_variable('a') == 5

    def test_plot_simple_function(self):
        """Test plotting a simple function."""
        x, y = self.plotter.plot_function("x**2", x_range=(-5, 5), show=False)

        assert len(x) > 0
        assert len(y) > 0
        assert len(x) == len(y)

        # Verify the function values
        assert y[len(y)//2] >= 0  # Center should be near 0
        assert y[0] > 0  # Ends should be positive
        assert y[-1] > 0

    def test_plot_trigonometric_function(self):
        """Test plotting trigonometric functions."""
        x, y = self.plotter.plot_function("sin(x)", x_range=(-3.14, 3.14), show=False)

        assert len(x) > 0
        assert len(y) > 0
        # Sin should be between -1 and 1
        assert np.all(y >= -1.1)  # Small margin for numerical errors
        assert np.all(y <= 1.1)

    def test_plot_with_custom_range(self):
        """Test plotting with custom x_range."""
        x, y = self.plotter.plot_function("x", x_range=(0, 10), show=False)

        assert x[0] == 0
        assert x[-1] == 10
        assert np.allclose(x, y)  # For y=x, x should equal y

    def test_plot_with_custom_points(self):
        """Test plotting with custom number of points."""
        x1, y1 = self.plotter.plot_function("x**2", num_points=50, show=False)
        x2, y2 = self.plotter.plot_function("x**2", num_points=200, show=False)

        assert len(x1) == 50
        assert len(x2) == 200

    def test_plot_with_styling(self):
        """Test plotting with custom styling options."""
        x, y = self.plotter.plot_function(
            "x**2",
            label="Parabola",
            color="red",
            linestyle="--",
            linewidth=3.0,
            show=False
        )

        assert len(x) > 0
        assert len(y) > 0

    def test_plot_undefined_points(self):
        """Test plotting function with undefined points."""
        # log(x) is undefined for x <= 0
        x, y = self.plotter.plot_function("log(x)", x_range=(-5, 5), show=False)

        # Should have NaN values for negative x
        assert np.any(np.isnan(y))

    def test_plot_complex_result(self):
        """Test plotting function that returns complex (takes real part)."""
        x, y = self.plotter.plot_function("sqrt(x)", x_range=(-5, 5), show=False)

        # Should handle negative inputs (complex results)
        assert len(x) > 0
        assert len(y) > 0
        assert not np.any(np.iscomplex(y))  # Should convert to real

    def test_invalid_x_range(self):
        """Test that invalid x_range raises error."""
        with pytest.raises(ValueError, match="Invalid x_range"):
            self.plotter.plot_function("x", x_range=(10, 5), show=False)

    def test_plot_multiple_functions(self):
        """Test plotting multiple functions."""
        expressions = ["sin(x)", "cos(x)", "tan(x)"]
        results = self.plotter.plot_multiple(
            expressions,
            x_range=(-3, 3),
            show=False
        )

        assert len(results) == 3
        for x, y in results:
            assert len(x) > 0
            assert len(y) > 0

    def test_plot_multiple_with_labels(self):
        """Test plotting multiple functions with custom labels."""
        expressions = ["x**2", "x**3"]
        labels = ["Quadratic", "Cubic"]

        results = self.plotter.plot_multiple(
            expressions,
            labels=labels,
            show=False
        )

        assert len(results) == 2

    def test_plot_multiple_with_colors(self):
        """Test plotting multiple functions with custom colors."""
        expressions = ["x", "x**2"]
        colors = ["red", "blue"]

        results = self.plotter.plot_multiple(
            expressions,
            colors=colors,
            show=False
        )

        assert len(results) == 2

    def test_plot_multiple_with_title(self):
        """Test plotting with custom title."""
        results = self.plotter.plot_multiple(
            ["sin(x)", "cos(x)"],
            title="Trigonometric Functions",
            show=False
        )

        assert len(results) == 2

    def test_plot_multiple_empty_list(self):
        """Test that empty expression list raises error."""
        with pytest.raises(ValueError, match="At least one expression"):
            self.plotter.plot_multiple([], show=False)

    def test_save_plot_png(self, tmp_path):
        """Test saving plot to PNG file."""
        self.plotter.plot_function("x**2", show=False)

        filepath = tmp_path / "test_plot.png"
        self.plotter.save_plot(str(filepath))

        assert filepath.exists()
        assert filepath.stat().st_size > 0

    def test_save_plot_pdf(self, tmp_path):
        """Test saving plot to PDF file."""
        self.plotter.plot_function("sin(x)", show=False)

        filepath = tmp_path / "test_plot.pdf"
        self.plotter.save_plot(str(filepath))

        assert filepath.exists()
        assert filepath.stat().st_size > 0

    def test_save_plot_with_dpi(self, tmp_path):
        """Test saving plot with custom DPI."""
        self.plotter.plot_function("x**2", show=False)

        filepath = tmp_path / "test_high_dpi.png"
        self.plotter.save_plot(str(filepath), dpi=600)

        assert filepath.exists()

    def test_plot_multiple_with_save(self, tmp_path):
        """Test plotting multiple functions and saving."""
        filepath = tmp_path / "multi_plot.png"

        results = self.plotter.plot_multiple(
            ["sin(x)", "cos(x)"],
            save_path=str(filepath),
            show=False
        )

        assert len(results) == 2
        assert filepath.exists()

    def test_clear_plot(self):
        """Test clearing the plot."""
        self.plotter.plot_function("x**2", show=False)
        self.plotter.clear()
        # If this doesn't raise an error, it's working

    def test_close_plot(self):
        """Test closing the plot."""
        self.plotter.plot_function("x**2", show=False)
        self.plotter.close()
        # If this doesn't raise an error, it's working


class TestConvenienceFunctions:
    """Tests for convenience functions."""

    def teardown_method(self):
        """Clean up after tests."""
        plt.close('all')

    def test_plot_function_convenience(self):
        """Test the plot_function convenience function."""
        x, y = plot_function("x**2", x_range=(-5, 5), show=False)

        assert len(x) > 0
        assert len(y) > 0

    def test_plot_multiple_convenience(self):
        """Test the plot_multiple convenience function."""
        results = plot_multiple(
            ["sin(x)", "cos(x)"],
            x_range=(-3.14, 3.14),
            show=False
        )

        assert len(results) == 2
        for x, y in results:
            assert len(x) > 0
            assert len(y) > 0

    def test_plot_multiple_with_save_convenience(self, tmp_path):
        """Test plot_multiple with save using convenience function."""
        filepath = tmp_path / "convenience_plot.png"

        results = plot_multiple(
            ["x", "x**2"],
            save_path=str(filepath),
            show=False
        )

        assert filepath.exists()


class TestIntegration:
    """Integration tests with the calculator."""

    def teardown_method(self):
        """Clean up after tests."""
        plt.close('all')

    def test_plot_with_constants(self):
        """Test plotting with mathematical constants."""
        plotter = Plotter()
        x, y = plotter.plot_function(
            "sin(pi * x)",
            x_range=(-2, 2),
            show=False
        )

        assert len(x) > 0
        assert len(y) > 0

    def test_plot_with_multiple_operations(self):
        """Test plotting complex expressions."""
        plotter = Plotter()
        x, y = plotter.plot_function(
            "2*x**2 + 3*x - 1",
            x_range=(-5, 5),
            show=False
        )

        assert len(x) > 0
        assert len(y) > 0

    def test_plot_exponential(self):
        """Test plotting exponential function."""
        plotter = Plotter()
        x, y = plotter.plot_function(
            "exp(x)",
            x_range=(-2, 2),
            show=False
        )

        assert len(x) > 0
        assert len(y) > 0
        assert np.all(y > 0)  # exp is always positive

    def test_plot_with_custom_evaluator_variables(self):
        """Test plotting with pre-set variables."""
        evaluator = Evaluator()
        evaluator.set_variable('a', 2)
        evaluator.set_variable('b', 3)

        plotter = Plotter(evaluator=evaluator)
        x, y = plotter.plot_function(
            "a*x + b",
            x_range=(-5, 5),
            show=False
        )

        # Should plot y = 2x + 3
        assert len(x) > 0
        assert len(y) > 0
        # Check a point: at x=0, y should be 3
        mid_idx = len(x) // 2
        assert abs(y[mid_idx] - 3) < 0.5  # Some tolerance


class TestEdgeCases:
    """Test edge cases and error handling."""

    def teardown_method(self):
        """Clean up after tests."""
        plt.close('all')

    def test_plot_constant_function(self):
        """Test plotting a constant function."""
        plotter = Plotter()
        x, y = plotter.plot_function("5", x_range=(-10, 10), show=False)

        assert len(x) > 0
        assert len(y) > 0
        assert np.allclose(y, 5)  # All y values should be 5

    def test_plot_zero_function(self):
        """Test plotting y = 0."""
        plotter = Plotter()
        x, y = plotter.plot_function("0", x_range=(-10, 10), show=False)

        assert len(x) > 0
        assert np.allclose(y, 0)

    def test_plot_very_large_range(self):
        """Test plotting with very large range."""
        plotter = Plotter()
        x, y = plotter.plot_function(
            "x",
            x_range=(-1000, 1000),
            num_points=100,
            show=False
        )

        assert len(x) == 100
        assert len(y) == 100

    def test_plot_very_small_range(self):
        """Test plotting with very small range."""
        plotter = Plotter()
        x, y = plotter.plot_function(
            "x**2",
            x_range=(0, 0.01),
            show=False
        )

        assert len(x) > 0
        assert len(y) > 0

    def test_plot_negative_range(self):
        """Test plotting with negative range."""
        plotter = Plotter()
        x, y = plotter.plot_function(
            "x**2",
            x_range=(-10, -1),
            show=False
        )

        assert len(x) > 0
        assert len(y) > 0
        assert np.all(y > 0)  # x^2 is always positive
