import unittest
from collections import Counter

from word_frequency_counter import count_words, show_top_words


class TestWordFrequencyCounter(unittest.TestCase):
    def test_english_words_and_apostrophes(self):
        result = count_words("Don't stop, don't stop!", skip_stop_words=False)
        self.assertEqual(result, Counter({"don't": 2, "stop": 2}))

    def test_bengali_and_accented_words_are_counted(self):
        result = count_words("আমি বাংলা ভালোবাসি। বাংলা café café", skip_stop_words=False)
        self.assertEqual(result["আমি"], 1)
        self.assertEqual(result["বাংলা"], 2)
        self.assertEqual(result["ভালোবাসি"], 1)
        self.assertEqual(result["café"], 2)

    def test_non_text_input(self):
        with self.assertRaises(ValueError):
            count_words(None)

    def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            show_top_words(Counter({'cat': 1}), limit=0)

    def test_stop_words_can_be_skipped(self):
        result = count_words("the cat and the dog")
        self.assertEqual(result, Counter({"cat": 1, "dog": 1}))


if __name__ == "__main__":
    unittest.main()
