import unittest
from Playerr import Player, CPU
from card import Card


class TestCPUDecision(unittest.TestCase):

    def setUp(self):
        self.player = Player("Thomas")
        self.cpu = CPU("CPU")
        self.cpu.hand = [
            Card("Safe", 1),
            Card("Safe", 1),
            Card("Negative", 0),
            Card("Double", 2)
        ]

    def test_cpu_ahead(self):
        """Test CPU card weights when the CPU is ahead."""
        self.cpu.score = 10
        self.player.score = 5
        weights = self.cpu.CPU_decision(self.player, 1)
        self.assertEqual(weights, [40, 40, 75, 15])

    def test_cpu_tied(self):
        """Test CPU card weights when both players have equal scores."""
        self.cpu.score = 5
        self.player.score = 5
        weights = self.cpu.CPU_decision(self.player, 1)
        self.assertEqual(weights, [60, 60, 15, 70])


if __name__ == "__main__":
    unittest.main()
