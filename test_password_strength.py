import unittest

from password_strength import check_password


class TestPasswordStrength(unittest.TestCase):
    def test_every_punctuation_mark_counts(self):
        for mark in "\\|`~'":
            strength, reasons = check_password("Abcdef1" + mark)
            self.assertEqual(strength, "Strong", mark)
            self.assertIn("Contains a special character", reasons)

    def test_non_text_password(self):
        with self.assertRaises(ValueError):
            check_password(None)

    def test_missing_special_character(self):
        strength, reasons = check_password("Abcdef12")
        self.assertEqual(strength, "Medium")
        self.assertIn("Missing a special character (like !, @, #)", reasons)


if __name__ == "__main__":
    unittest.main()
