import card
import Playerr
class Game: 
    def __init__(self, players, current_round, current_bid, winning_score):
        self.players = players
        self.current_round =current_round
        self.current_bid = current_bid
        self.winning_score = winning_score
    def create_deck(self, player):
        player.hand = [
            card.Card("Safe", 1, flipped=False),
            card.Card("Safe", 1, flipped=False),
            card.Card("Negative", 0, flipped=False),
            card.Card("Double", 2, flipped=False)

        ]
    def distribute_cards():
        #Primary author: Not Sammy
        pass
    def place_bid():
        #Primary author: Not Sammy
        pass
    def place_wager():
        #Primary author: Not Sammy

        pass
    def calculate_score():
        #Primary author: Not Sammy
        pass
    def pass_turn():
        pass
    def check_winner():
        pass

def main(User_selections):
    pass

#if __name__ == "__main__":
    