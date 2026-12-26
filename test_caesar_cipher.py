import unittest

from caesar_cipher import shift_text


class ShiftTextTest(unittest.TestCase):
    def test_encrypt_and_decrypt(self):
        self.assertEqual(shift_text("Hello, World!", 3), "Khoor, Zruog!")
        self.assertEqual(shift_text("Khoor, Zruog!", -3), "Hello, World!")

    def test_wrap_around_alphabet(self):
        self.assertEqual(shift_text("xyz XYZ", 3), "abc ABC")

    def test_non_english_letters_stay_same(self):
        self.assertEqual(shift_text("café 123", 1), "dbgé 123")


if __name__ == "__main__":
    unittest.main()
