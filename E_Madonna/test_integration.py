import unittest
import numpy as np

from integration import (trapz,simpson,simpson_with_final_trapezoid
)


class TestNumericalIntegration(unittest.TestCase):

    def test_trapz(self):
        x = [0, 1, 2]
        y = [0, 1, 4]

        result = trapz(x, y)

        self.assertAlmostEqual(result, 3.0)

    def test_trapz_two_points(self):
        x = [0, 2]
        y = [1, 3]

        result = trapz(x, y)

        self.assertAlmostEqual(result, 4.0)

    def test_simpson(self):
        x = [0, 1, 2]
        y = [0, 1, 4]

        result = simpson(x, y)

        self.assertAlmostEqual(result, 8 / 3)

    def test_simpson_odd_intervals(self):
        x = [0, 1, 2, 3]
        y = [0, 1, 4, 9]

        with self.assertRaises(ValueError):
            simpson(x, y)

    def test_simpson_unequal_spacing(self):
        x = [0, 1, 2, 4, 5]
        y = [0, 1, 4, 16, 25]

        with self.assertRaises(ValueError):
            simpson(x, y)

    def test_non_increasing_x(self):
        x = [0, 2, 1]
        y = [0, 4, 1]

        with self.assertRaises(ValueError):
            trapz(x, y)

    def test_unequal_lengths(self):
        x = [0, 1, 2]
        y = [0, 1]

        with self.assertRaises(ValueError):
            trapz(x, y)

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            trapz([], [])

    def test_simpson_with_final_trapezoid(self):
        x = [0, 1, 2, 3]
        y = [0, 1, 4, 9]

        result = simpson_with_final_trapezoid(x, y)

        self.assertAlmostEqual(result, 8 / 3 + 6.5)

    def test_trapz_numpy_arrays(self):
        x = np.array([0, 1, 2])
        y = np.array([0, 1, 4])

        result = trapz(x, y)

        self.assertAlmostEqual(result, 3.0)

if __name__ == "__main__":
    unittest.main()