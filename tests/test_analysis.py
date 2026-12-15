import unittest

from analysis import (
    bias,
    mean_absolute_error,
    motion_error,
    maximum_absolute_error,
    root_mean_square_error,
)
from engine import Engine


class AnalysisTests(unittest.TestCase):
    def test_paired_error_metrics(self):
        actual = (1, 4, 2)
        expected = (0, 2, 2)
        self.assertAlmostEqual(mean_absolute_error(actual, expected), 1)
        self.assertAlmostEqual(root_mean_square_error(actual, expected), (5 / 3) ** 0.5)
        self.assertEqual(maximum_absolute_error(actual, expected), 2)
        self.assertAlmostEqual(bias(actual, expected), 1)

    def test_motion_error_is_zero_without_drag(self):
        result = motion_error(Engine(v=10, ang=45, h=2, r=0), samples=31)
        self.assertLess(result["trajectory"]["x"]["rmse"], 1e-8)
        self.assertLess(result["trajectory"]["y"]["rmse"], 1e-5)
        self.assertLess(result["events"]["range"]["absolute_error"], 2e-5)

    def test_motion_error_reports_drag_deviation(self):
        result = motion_error(Engine(v=20, ang=45, h=2, r=0.01), samples=31)
        self.assertGreater(result["trajectory"]["x"]["rmse"], 0)
        self.assertGreater(result["events"]["range"]["absolute_error"], 0)

    def test_paired_metrics_reject_different_lengths(self):
        with self.assertRaises(ValueError):
            mean_absolute_error((1, 2), (1,))


if __name__ == "__main__":
    unittest.main()
