import unittest

from rock_paper_scissors import round_winner


class RoundWinnerTest(unittest.TestCase):
    def test_player_wins(self):
        self.assertEqual(round_winner("rock", "scissors"), "player")
        self.assertEqual(round_winner("paper", "rock"), "player")
        self.assertEqual(round_winner("scissors", "paper"), "player")

    def test_computer_wins_and_tie(self):
        self.assertEqual(round_winner("rock", "paper"), "computer")
        self.assertEqual(round_winner("paper", "paper"), "tie")

    def test_invalid_choice(self):
        with self.assertRaises(ValueError):
            round_winner("stone", "rock")


if __name__ == "__main__":
    unittest.main()
