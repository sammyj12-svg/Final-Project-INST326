# Patrick Conron - tests for the bidding phase
# Run from the repo folder with bidding.py next to this file:
#   python test_bidding.py

import unittest

from bidding import Bidding, BiddingError
from Playerr import Player


class TestBidding(unittest.TestCase):

    def setUp(self):
        self.alice = Player("Alice")
        self.bob = Player("Bob")
        self.cpu = Player("CPU-1")
        self.players = [self.alice, self.bob, self.cpu]

    def test_valid_bids_are_limited_by_cards_on_table(self):
        bidding = Bidding(self.players, cards_on_table=3)
        self.assertEqual(bidding.valid_bids(), [1, 2, 3])

    def test_bid_within_range_is_accepted(self):
        bidding = Bidding(self.players, cards_on_table=3)
        self.assertEqual(bidding.place_bid(self.alice, 2), 2)
        self.assertIs(bidding.high_bidder, self.alice)
        self.assertEqual(bidding.current_bid, 2)

    def test_bid_above_cards_on_table_is_rejected(self):
        bidding = Bidding(self.players, cards_on_table=3)
        with self.assertRaises(BiddingError):
            bidding.place_bid(self.alice, 4)

    def test_bid_must_beat_current_bid(self):
        bidding = Bidding(self.players, cards_on_table=3)
        bidding.place_bid(self.alice, 2)
        with self.assertRaises(BiddingError):
            bidding.place_bid(self.bob, 2)

    def test_out_of_turn_bid_is_rejected(self):
        bidding = Bidding(self.players, cards_on_table=3)
        with self.assertRaises(BiddingError):
            bidding.place_bid(self.bob, 1)

    def test_passed_player_is_removed_and_skipped(self):
        bidding = Bidding(self.players, cards_on_table=3)
        bidding.pass_turn(self.alice)
        self.assertNotIn(self.alice, bidding.active)
        self.assertIs(bidding.next_player(), self.bob)

    def test_high_bidder_cannot_pass(self):
        bidding = Bidding(self.players, cards_on_table=3)
        bidding.place_bid(self.alice, 1)
        bidding.pass_turn(self.bob)
        bidding.pass_turn(self.cpu)
        with self.assertRaises(BiddingError):
            bidding.pass_turn(self.alice)

    def test_last_bidder_wins_when_others_pass(self):
        bidding = Bidding(self.players, cards_on_table=3)
        bidding.place_bid(self.alice, 2)
        bidding.pass_turn(self.bob)
        self.assertIsNone(bidding.winner())  # CPU still in
        bidding.pass_turn(self.cpu)
        self.assertTrue(bidding.is_finished())
        self.assertIs(bidding.winner(), self.alice)

    def test_everyone_passing_means_no_winner(self):
        bidding = Bidding(self.players, cards_on_table=3)
        bidding.pass_turn(self.alice)
        bidding.pass_turn(self.bob)
        bidding.pass_turn(self.cpu)
        self.assertTrue(bidding.is_finished())
        self.assertIsNone(bidding.winner())


if __name__ == "__main__":
    unittest.main()
