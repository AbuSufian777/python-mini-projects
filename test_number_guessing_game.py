import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import number_guessing_game


class NumberGuessingGameTest(unittest.TestCase):
    def test_invalid_guesses_do_not_crash_or_count(self):
        answers = iter(["abc", "0", "101", "50"])
        output = io.StringIO()
        with patch.object(number_guessing_game.random, "randint", return_value=50):
            with patch("builtins.input", side_effect=lambda prompt="": next(answers)):
                with redirect_stdout(output):
                    number_guessing_game.main()
        text = output.getvalue()
        self.assertIn("Please enter a whole number between 1 and 100.", text)
        self.assertIn("Please enter a number between 1 and 100.", text)
        self.assertIn("You guessed it in 1 attempts.", text)


if __name__ == "__main__":
    unittest.main()
