# Patrick Conron - milestone test for place_card()
# Run from the repo folder after pasting place_card_additions.py methods into Playerr.py:
#   python test_place_card.py
#
# Creates sample players, gives each a hand, and checks that every player can
# place every card in their hand, that the card moves hand -> played_cards,
# and that the CPU override still works through super().

import unittest

from card import Card
from Playerr import Player, CPU


class TestPlaceCard(unittest.TestCase):

    def make_hand(self):
        return [Card("safe", 1), Card("negative", 0), Card("double", 2), Card("safe", 1)]

    def test_each_player_can_place_all_cards(self):
        players = [Player("Alice"), Player("Bob"), CPU("CPU-1")]
        for player in players:
            player.hand = self.make_hand()
            for card in list(player.hand):
                player.place_card(card)
            self.assertEqual(player.hand, [], f"{player.name} still has cards in hand")
            self.assertEqual(len(player.played_cards), 4, f"{player.name} did not place all cards")

    def test_card_moves_from_hand_to_table(self):
        player = Player("Alice")
        card = Card("double", 2)
        player.hand = [card]
        placed = player.place_card(card)
        self.assertIs(placed, card)
        self.assertNotIn(card, player.hand)
        self.assertIn(card, player.played_cards)

    def test_placing_card_not_in_hand_raises(self):
        player = Player("Alice")
        player.hand = [Card("safe", 1)]
        with self.assertRaises(ValueError):
            player.place_card(Card("negative", 0))

    def test_cpu_override_uses_super(self):
        cpu = CPU("CPU-1")
        card = Card("safe", 1)
        cpu.hand = [card]
        cpu.place_card(card)
        self.assertIn(card, cpu.played_cards)
        self.assertNotIn(card, cpu.hand)


if __name__ == "__main__":
    unittest.main()
