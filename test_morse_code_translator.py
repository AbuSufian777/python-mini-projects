import unittest

from morse_code_translator import morse_to_text, text_to_morse


class TextToMorseTest(unittest.TestCase):
    def test_words(self):
        self.assertEqual(text_to_morse("SOS help"), "... --- ... / .... . .-.. .--.")

    def test_digits_and_punctuation(self):
        self.assertEqual(text_to_morse("Room 101!"), ".-. --- --- -- / .---- ----- .---- -.-.--")

    def test_unsupported_character(self):
        with self.assertRaises(ValueError):
            text_to_morse("hello ~")

    def test_decode_round_trip(self):
        self.assertEqual(morse_to_text(text_to_morse('SOS help 101')), 'SOS HELP 101')

    def test_decode_unknown_code(self):
        with self.assertRaises(ValueError):
            morse_to_text('... ..--..-- ...')

    def test_decode_empty_word(self):
        for bad in ('... // ...', '/ ...', '... /'):
            with self.assertRaises(ValueError):
                morse_to_text(bad)

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            text_to_morse("   ")


if __name__ == "__main__":
    unittest.main()
