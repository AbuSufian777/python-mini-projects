import unittest

from bmi_calculator import bmi_category, calculate_bmi


class BmiTest(unittest.TestCase):
    def test_calculate_bmi(self):
        self.assertAlmostEqual(calculate_bmi(70, 1.75), 22.86, places=2)

    def test_categories(self):
        self.assertEqual(bmi_category(17), "underweight")
        self.assertEqual(bmi_category(22), "normal")
        self.assertEqual(bmi_category(27), "overweight")
        self.assertEqual(bmi_category(32), "obese")

    def test_zero_height(self):
        with self.assertRaises(ValueError):
            calculate_bmi(70, 0)

    def test_invalid_category_input(self):
        for bad in (float('nan'), float('inf'), 0, -1, True, '22'):
            with self.assertRaises(ValueError):
                bmi_category(bad)

    def test_bool_weight(self):
        with self.assertRaises(ValueError):
            calculate_bmi(True, 1.75)

    def test_result_too_large(self):
        with self.assertRaises(ValueError):
            calculate_bmi(70, 1e-200)

    def test_negative_weight(self):
        with self.assertRaises(ValueError):
            calculate_bmi(-70, 1.75)


if __name__ == "__main__":
    unittest.main()
