import unittest
import numpy as np

from integration import (trapz,simpson,simpson_with_final_trapezoid
)


class TestNumericalIntegration(unittest.TestCase):

    # Test 1: Trapezoidal Rule - valid case (lecture example, f(x) = x^2)
    def test_trapz(self):
        x = [0, 1, 2]
        y = [0, 1, 4]

        result = trapz(x, y)

        self.assertAlmostEqual(result, 3.0)

    # Test 2: Trapezoidal Rule - boundary case (two data points only)
    def test_trapz_two_points(self):
        x = [0, 2]
        y = [1, 3]

        # area = h * (y0 + y1) / 2 = 2 * (1 + 3) / 2 = 4
        result = trapz(x, y)

        self.assertAlmostEqual(result, 4.0)

    # Test 3: Simpson's 1/3 Rule - valid case (lecture example)
    def test_simpson(self):
        x = [0, 1, 2]
        y = [0, 1, 4]

        result = simpson(x, y)

        self.assertAlmostEqual(result, 8 / 3)

    # Test 4: Simpson must reject an odd number of intervals
    def test_simpson_odd_intervals(self):
        x = [0, 1, 2, 3]
        y = [0, 1, 4, 9]

        with self.assertRaises(ValueError):
            simpson(x, y)

    # Test 5: Simpson must reject unequal spacing
    def test_simpson_unequal_spacing(self):
        x = [0, 1, 2, 4, 5]
        y = [0, 1, 4, 16, 25]

        with self.assertRaises(ValueError):
            simpson(x, y)

    # Test 6: Reject non-increasing x values
    def test_non_increasing_x(self):
        x = [0, 2, 1]
        y = [0, 4, 1]

        with self.assertRaises(ValueError):
            trapz(x, y)

    # Test 7: Reject x and y with different lengths
    def test_unequal_lengths(self):
        x = [0, 1, 2]
        y = [0, 1]

        with self.assertRaises(ValueError):
            trapz(x, y)

    # Test 8: Reject empty input
    def test_empty_input(self):
        with self.assertRaises(ValueError):
            trapz([], [])

    # Test 9: Simpson with final Trapezoidal interval
    # Simpson on [0, 2] = 8/3, trapezoid on [2, 3] = (4 + 9) / 2 = 6.5
    def test_simpson_with_final_trapezoid(self):
        x = [0, 1, 2, 3]
        y = [0, 1, 4, 9]

        result = simpson_with_final_trapezoid(x, y)

        self.assertAlmostEqual(result, 8 / 3 + 6.5)

        # Test 10: Trapezoidal Rule accepts NumPy arrays
    def test_trapz_numpy_arrays(self):
        x = np.array([0, 1, 2])
        y = np.array([0, 1, 4])

        result = trapz(x, y)

        self.assertAlmostEqual(result, 3.0)

if __name__ == "__main__":
    unittest.main()