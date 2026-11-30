import Game_functions
"""

Module: Main_game.py
Responsibility: Control the overall gameplay and manage the different phases of each round.

class Game: An instance of the Game class represents one game session.

Attributes:
players: List of players in the game
current_round: current round number
current_bid: highest bid in the round
winning_score: points needed to win the game


Methods:
create_deck()
Inputs: Starting card settings
Behavior: Creates the starting cards
Returns: List of Card objects


distribute_cards():
Inputs: Players and starting cards
Behavior: Gives each player their starting cards
Result: Updates player hands


place_bid():
Inputs: Current bid and proposed bid
Behavior: Checks whether the proposed bid is valid
Returns: Accepted bid or invalid result


place_wager():
Inputs: Player's score, bid, and wager
Behavior: Checks whether the wager is allowed
Returns: Accepted wager or invalid result


calculate_score():
Inputs: Player's score, wager, and round outcome
Behavior: Calculates points gained or lost
Returns: Updated score


pass_turn():
Inputs: Current player and bidding state
Behavior: Records that the player passed
Result: Updates the bidding phase


check_winner():
Inputs: Player scores and remaining cards
Behavior: Checks whether someone has won
Returns: Winning player or None

Function: main()
Inputs: User selections
Behavior: Starts the game and manages the text-based interface
Result: Runs the game until someone wins

"""
class Game: 
    def __init__(self, players, current_round, current_bid, winning_score):
        self.players = players
        self.current_round =current_round
        self.current_bid = current_bid
        self.winning_score = winning_score
    def create_deck():
        pass
    def distribute_cards():
        pass
    def place_bid():
        pass
    def place_wager():
        pass
    def calculate_score():
        pass
    def pass_turn():
        pass
    def check_winner():
        pass

def main(User_selections):
    pass
    