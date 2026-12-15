# Patrick Conron - tests for the wagering phase
# Run from the repo folder with wagering.py next to this file:
#   python test_wagering.py

import unittest

from card import Card
from Playerr import Player
from wagering import WagerError, place_wager, reveal_cards, resolve_wager, valid_wagers


class TestWagering(unittest.TestCase):

    def test_valid_wagers_capped_by_cards_on_table(self):
        self.assertEqual(valid_wagers(3), [1, 2, 3])

    def test_wager_in_range_is_accepted(self):
        self.assertEqual(place_wager(2, 3), 2)

    def test_wager_above_cards_on_table_is_rejected(self):
        with self.assertRaises(WagerError):
            place_wager(4, 3)

    def test_zero_wager_is_rejected(self):
        with self.assertRaises(WagerError):
            place_wager(0, 3)

    def test_reveal_succeeds_with_enough_safe_cards(self):
        cards = [Card("Safe", 1), Card("Double", 2), Card("Safe", 1)]
        self.assertEqual(reveal_cards(cards, 2), "success")

    def test_reveal_hits_negative_first(self):
        cards = [Card("Negative", 0), Card("Safe", 1), Card("Safe", 1)]
        self.assertEqual(reveal_cards(cards, 2), "negative")

    def test_reveal_runs_out_of_cards(self):
        cards = [Card("Safe", 1)]
        self.assertEqual(reveal_cards(cards, 2), "short")

    def test_success_adds_wager_to_score(self):
        player = Player("Alice", score=5)
        self.assertEqual(resolve_wager(player, 3, "success"), 3)
        self.assertEqual(player.score, 8)

    def test_short_reveal_subtracts_wager_and_keeps_cards(self):
        player = Player("Alice", score=5)
        player.hand = [Card("Safe", 1), Card("Safe", 1)]
        self.assertEqual(resolve_wager(player, 3, "short"), -3)
        self.assertEqual(player.score, 2)
        self.assertEqual(len(player.hand), 2)

    def test_negative_reveal_subtracts_wager_and_removes_a_card(self):
        player = Player("Alice", score=5)
        player.hand = [Card("Safe", 1), Card("Safe", 1)]
        self.assertEqual(resolve_wager(player, 3, "negative"), -3)
        self.assertEqual(player.score, 2)
        self.assertEqual(len(player.hand), 1)


if __name__ == "__main__":
    unittest.main()
