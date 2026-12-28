import unittest

from array_stats import (
    array_summary,
    mean,
    median,
    mode,
    second_largest,
    value_range,
)


class TestArrayStats(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([10, 20, 30]), 20.0)
        self.assertEqual(mean([5]), 5.0)

    def test_mean_and_median_very_large_values(self):
        self.assertEqual(mean([1e308, 1e308]), 1e308)
        self.assertEqual(median([1e308, 1e308]), 1e308)

    def test_median_odd_and_even(self):
        self.assertEqual(median([30, 10, 20]), 20.0)
        self.assertEqual(median([10, 20, 30, 40]), 25.0)

    def test_mode(self):
        self.assertEqual(mode([10, 20, 20, 30]), [20.0])
        self.assertEqual(mode([10, 10, 20, 20, 30]), [10.0, 20.0])
        self.assertEqual(mode([7]), [7.0])

    def test_range(self):
        self.assertEqual(value_range([10, 40, 20]), 30.0)
        self.assertEqual(value_range([5, 5, 5]), 0.0)

    def test_second_largest(self):
        self.assertEqual(second_largest([10, 40, 40, 30]), 30.0)
        self.assertEqual(second_largest([5, 5, 5]), None)
        self.assertEqual(second_largest([5]), None)

    def test_summary(self):
        result = array_summary([10, 20, 20, 30, 40])
        self.assertEqual(result["count"], 5)
        self.assertEqual(result["mean"], 24.0)
        self.assertEqual(result["median"], 20.0)
        self.assertEqual(result["mode"], [20.0])
        self.assertEqual(result["range"], 30.0)
        self.assertEqual(result["largest"], 40.0)
        self.assertEqual(result["smallest"], 10.0)
        self.assertEqual(result["second_largest"], 30.0)

    def test_empty_and_invalid(self):
        with self.assertRaises(ValueError):
            mean([])
        with self.assertRaises(ValueError):
            median([])
        with self.assertRaises(ValueError):
            mode([])
        with self.assertRaises(ValueError):
            value_range([])
        with self.assertRaises(ValueError):
            second_largest([])
        with self.assertRaises(ValueError):
            array_summary([])
        with self.assertRaises(ValueError):
            mean([10, "20"])
        with self.assertRaises(ValueError):
            mean([10, True])
        with self.assertRaises(ValueError):
            mean([10, float("inf")])


if __name__ == "__main__":
    unittest.main()
