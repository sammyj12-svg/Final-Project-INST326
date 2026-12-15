# Patrick Conron - bidding phase
#
# Players take turns raising a bid (how many safe cards they think are on the
# table) or passing. A player who passes is out for the rest of the bidding.
# The highest bidder holds the bid and cannot pass. Bidding ends when only the
# highest bidder is still in, or when every player has passed.
#
# Techniques: optional parameters, comprehensions, and conditional expressions.


class BiddingError(ValueError):
    # Raised when a bid or pass breaks the bidding rules.
    pass


class Bidding:
    # Tracks one bidding phase for a round.
    # Primary Author: Patrick Conron

    def __init__(self, players, cards_on_table, current_bid=0):
        self.players = list(players)
        self.cards_on_table = cards_on_table
        self.current_bid = current_bid
        self.high_bidder = None
        self.active = list(players)
        self.turn_index = -1

    def valid_bids(self):
        # Bids must go higher than the current bid and no higher than the cards on the table.
        return [amount for amount in range(self.current_bid + 1, self.cards_on_table + 1)]

    def next_player(self):
        # Returns the next player still in the bidding, in seat order, or None when no one is left.
        if not self.active:
            return None
        count = len(self.players)
        for step in range(1, count + 1):
            candidate = self.players[(self.turn_index + step) % count]
            if candidate in self.active:
                return candidate
        return None

    def place_bid(self, player, amount):
        # Records a bid if it is this player's turn and the amount is valid.
        if player not in self.active:
            raise BiddingError(f"{player.name} has already passed")
        if player is not self.next_player():
            raise BiddingError(f"it is not {player.name}'s turn")
        if amount not in self.valid_bids():
            raise BiddingError(f"bid must be between {self.current_bid + 1} and {self.cards_on_table}")
        self.current_bid = amount
        self.high_bidder = player
        self.turn_index = self.players.index(player)
        return amount

    def pass_turn(self, player):
        # Removes the player from the bidding. The highest bidder cannot pass.
        if player not in self.active:
            raise BiddingError(f"{player.name} has already passed")
        if player is not self.next_player():
            raise BiddingError(f"it is not {player.name}'s turn")
        if player is self.high_bidder:
            raise BiddingError(f"{player.name} holds the highest bid and cannot pass")
        self.active.remove(player)
        self.turn_index = self.players.index(player)
        return player

    def is_finished(self):
        # Bidding ends when no one is left, or when only the highest bidder remains.
        if not self.active:
            return True
        return len(self.active) == 1 and self.active[0] is self.high_bidder

    def winner(self):
        # The highest bidder once bidding is finished, otherwise None.
        return self.high_bidder if self.is_finished() else None
