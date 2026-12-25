import unittest

from temperature_converter import convert


class ConvertTest(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertEqual(convert(100, "c", "f"), 212)

    def test_fahrenheit_to_celsius(self):
        self.assertEqual(convert(32, "f", "c"), 0)

    def test_celsius_to_kelvin(self):
        self.assertEqual(convert(0, "c", "k"), 273.15)

    def test_kelvin_to_fahrenheit(self):
        self.assertAlmostEqual(convert(273.15, "k", "f"), 32)


if __name__ == "__main__":
    unittest.main()
