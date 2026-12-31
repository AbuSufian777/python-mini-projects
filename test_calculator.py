import unittest

from calculator import calculate


class CalculateTest(unittest.TestCase):
    def test_basic_operations(self):
        self.assertEqual(calculate(6, "+", 3), 9)
        self.assertEqual(calculate(6, "-", 3), 3)
        self.assertEqual(calculate(6, "*", 3), 18)
        self.assertEqual(calculate(6, "/", 3), 2)

    def test_operator_with_spaces(self):
        self.assertEqual(calculate(6, " + ", 3), 9)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(6, "/", 0)

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculate(6, "%", 3)

    def test_result_too_large(self):
        with self.assertRaises(ValueError):
            calculate(1e308, '*', 10)
        with self.assertRaises(ValueError):
            calculate(1e308, '/', 1e-308)

    def test_not_a_number(self):
        with self.assertRaises(ValueError):
            calculate(float("nan"), "+", 3)


if __name__ == "__main__":
    unittest.main()
