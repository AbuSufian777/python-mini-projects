import unittest

from currency_converter import convert_from_bdt


class ConvertFromBdtTest(unittest.TestCase):
    def test_convert(self):
        self.assertEqual(convert_from_bdt(1220, "usd"), 10.0)
        self.assertEqual(convert_from_bdt(145, " INR "), 100.0)
        self.assertEqual(convert_from_bdt(0, "EUR"), 0.0)

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            convert_from_bdt(-100, "USD")
        with self.assertRaises(ValueError):
            convert_from_bdt(float("nan"), "USD")
        with self.assertRaises(ValueError):
            convert_from_bdt("100", "USD")

    def test_unknown_currency(self):
        with self.assertRaises(ValueError):
            convert_from_bdt(100, "JPY")


if __name__ == "__main__":
    unittest.main()
