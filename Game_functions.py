"""
Module: Game_functions.py
Responsibility: Manage player information, card interactions, and CPU opponents.
Classes: Player, Card, CPU.

class Player: an instance is one participant.

Attributes:
name: name of player
hand: list of Card objects that haven’t been played
played_cards: stack of Card objects that have been placed down
score: players current point total
eliminated: returns True once the player has no cards in hand

Methods:
select_card()
Inputs: The player’s hand and selected card
Behavior: Checks whether the selected card is available in the players hand
Returns: The selected card object if the selection is valid


place_card()
Inputs: The selected Card
Behavior: Moves the selected card from the players hand to their played cards
Returns: the selected card object if the selection is valid


remove_card()
Inputs: The player's current hand.
Behavior: Removes a random card when the player loses a round.
Result: Updates the player's hand and elimination status if needed

class Card: an instance represents one card

Attributes:
card_type: either “safe”, “negative”, or “double”
points: what the card is worth if it is flipped
flipped: whether the card has been flipped

Methods:
flip_card(): 
inputs: None
behavior: turns the card face up
returns: card_type() to recognize value

class CPU: an instance represents a computer player

Attributes:
Everything is inherited from Player

Methods:
select_card()
Inputs: CPU's current hand
Behavior: Chooses a card to place without user input
Returns: Selected Card object


CPU_decision()
Inputs: Current bid, cards on the table, and CPU's score
Behavior: Estimates the chance of success and decides whether to bid or pass
Returns: CPU's decision and proposed bid

"""

class Player:
    def __init__(self, name, played_cards, score, eliminated=False):
        self.name = name
        self.hand = []
        self.played_cards = played_cards
        self.score = score
        self.eliminated = eliminated
    def select_card (self):
        print(self.hand)
        while True:
            selection = input(f"Please choose the card number you would like to select from your hand: {self.hand}")
            if selection in self.hand:
                selected_card = selection
                return selected_card
            else: 
                print("Please select a valid item from your hand")

    def place_card(self, selected_card):
        pass
    def remove_card(self, selected_card):
        pass
    
class Card:
    def __init__(self, card_type, points, flipped=False):
        self.card_type = card_type
        self.points = points
        self.flipped = flipped
    
    def flip_card():
        pass
class CPU (Player):
    def __init__(self):
        super()
        
    def select_card():
        pass
    
    def CPU_decision():
        #algorithm goes here 
        pass
      