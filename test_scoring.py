# Patrick Conron - tests for scoring and winner checks
# Run from the repo folder with scoring.py next to this file:
#   python test_scoring.py

import unittest

from Playerr import Player
from scoring import calculate_score, check_winner


class TestScoring(unittest.TestCase):

    def test_calculate_score_maps_names_to_scores(self):
        players = [Player("Alice", score=3), Player("Bob", score=7)]
        self.assertEqual(calculate_score(players), {"Alice": 3, "Bob": 7})

    def test_no_winner_below_target(self):
        players = [Player("Alice", score=3), Player("Bob", score=4)]
        self.assertIsNone(check_winner(players, 10))

    def test_player_reaching_target_wins(self):
        alice = Player("Alice", score=10)
        bob = Player("Bob", score=4)
        self.assertIs(check_winner([alice, bob], 10), alice)

    def test_higher_score_wins_when_both_reach_target(self):
        alice = Player("Alice", score=11)
        bob = Player("Bob", score=10)
        self.assertIs(check_winner([alice, bob], 10), alice)

    def test_tie_at_top_has_no_winner(self):
        alice = Player("Alice", score=10)
        bob = Player("Bob", score=10)
        self.assertIsNone(check_winner([alice, bob], 10))

    def test_eliminated_player_cannot_win(self):
        alice = Player("Alice", score=12)
        alice.eliminated = True
        bob = Player("Bob", score=10)
        self.assertIs(check_winner([alice, bob], 10), bob)


if __name__ == "__main__":
    unittest.main()
