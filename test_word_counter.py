import unittest

from word_counter import count_text


class CountTextTest(unittest.TestCase):
    def test_count(self):
        result = count_text("I love programming!")
        self.assertEqual(result["words"], 3)
        self.assertEqual(result["longest_word"], "programming")

    def test_tabs_and_newlines_are_not_counted_as_characters(self):
        result = count_text("a\tb\nc d")
        self.assertEqual(result["words"], 4)
        self.assertEqual(result["characters_without_spaces"], 4)

    def test_punctuation_only_is_not_a_word(self):
        result = count_text('hello !!! world ...')
        self.assertEqual(result['words'], 2)

    def test_non_text_input(self):
        with self.assertRaises(ValueError):
            count_text(None)

    def test_empty_text(self):
        result = count_text("")
        self.assertEqual(result["words"], 0)
        self.assertEqual(result["longest_word"], "")


if __name__ == "__main__":
    unittest.main()
