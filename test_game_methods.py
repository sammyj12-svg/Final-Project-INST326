import unittest
from main_game import Game
from Playerr import Player
from bidding import Bidding


class TestGameMethods(unittest.TestCase):

    def setUp(self):
        self.player1 = Player("Thomas")
        self.player2 = Player("CPU")
        self.game = Game([self.player1, self.player2], 0, 0, 15)

    def test_calculate_score_success(self):
        self.player1.score = 5
        result = self.game.calculate_score(self.player1, 3, "success")
        self.assertEqual(result, 8)

    def test_calculate_score_failure(self):
        self.player1.score = 5
        result = self.game.calculate_score(self.player1, 3, "short")
        self.assertEqual(result, 2)

    def test_calculate_score_invalid_wager(self):
        with self.assertRaises(ValueError):
            self.game.calculate_score(self.player1, 0, "success")

    def test_pass_turn(self):
        bidding = Bidding([self.player1, self.player2], 4)
        result = self.game.pass_turn(bidding, self.player1)
        self.assertEqual(result, self.player2)
        self.assertNotIn(self.player1, bidding.active)

    def test_check_winner_target_score(self):
        self.player1.score = 15
        self.assertEqual(self.game.check_winner(), self.player1)

    def test_check_winner_no_winner(self):
        self.player1.score = 5
        self.player2.score = 10
        self.assertIsNone(self.game.check_winner())

    def test_check_winner_elimination(self):
        self.player2.eliminated = True
        self.assertEqual(self.game.check_winner(), self.player1)


if __name__ == "__main__":
    unittest.main()