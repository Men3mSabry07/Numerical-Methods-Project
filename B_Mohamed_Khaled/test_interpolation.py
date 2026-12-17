
import unittest
from interpolation import interpolate


class TestInterpolation(unittest.TestCase):

    def test_interpolation_inside_range(self):
        result = interpolate([1, 3], [10, 30], 2)
        self.assertAlmostEqual(result, 20.0)

    def test_extrapolation_outside_range(self):
        result = interpolate([1, 3], [10, 30], 4)
        self.assertAlmostEqual(result, 40.0)

    def test_duplicate_x_values_are_rejected(self):
        with self.assertRaises(ValueError):
            interpolate([1, 2, 2], [10, 20, 25], 2)

    def test_different_list_lengths_are_rejected(self):
        with self.assertRaises(ValueError):
            interpolate([1, 2, 3], [10, 20], 2)


if __name__ == "__main__":
    unittest.main()
