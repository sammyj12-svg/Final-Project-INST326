import random
import card
import wagering

class Player:
    def __init__(self, name, score=0, eliminated=False):
        #Represents a human player in the game.
        #Primary Author: Sammy Joseph
        #Techniques: optional parameters and/or keyword arguments


        self.name = name
        self.hand = []
        self.played_cards = []
        self.score = score
        self.round_score = 0
        self.eliminated = eliminated
        
    def __str__(self):
        #Returns a string representation of player and stats. 
        #Primary Author: Sammy Joseph 
        #Techniques: magic methods other than __init__() 
        return f"Name:{self.name} Score:{self.score} Hand:{self.hand}"
    
    def select_card (self):
        #Creates an input loop where it is not finished until the player 
        #enters a valid index for a card in their hand displayed in self.hand.
        #Primary Author: Sammy Joseph 
        #Techniques:  

        while True:
            try:
                selection = int(input(f"Please choose the card number you would like to play from your hand: "))
                if 0 <= selection < len(self.hand):
                    selected_card = self.hand.pop(selection)
                    self.played_cards.append(selected_card)      
                    return selected_card 
                else:
                    print("Please select a valid card number")
         
            except ValueError: 
                print ("Please enter a valid card in your hand")
          
    def remove_card(self): 
        #For if you flip a negative card
        #Primary Author: Sammy Joseph 
        #Techniques: f strings, 
        if len(self.hand) != 0: 
            card_lost = random.choice(self.hand)
            self.hand.remove(card_lost)
            print(f"you lost a {card_lost} card")
        else:
            self.eliminated = True
            print("You have been eliminated")
            
        
class CPU (Player):
    
    def __init__(self, name, score=0, eliminated=False):
        #Techniques: super()
        super().__init__(name, score, eliminated)
        self.bid_probability = 0



        
        
    def select_card(self, round_count, other_player):
        weights = self.CPU_decision(other_player, round_count)
        selection = random.choices(self.hand, weights=weights, k=1)[0]
        self.hand.remove(selection)
        self.played_cards.append(selection)

        return selection
    def CPU_bidding_decision(self, bidding, cards_on_table, other_player, selecting=False):

        # Calculate bidding probability
        decision_help = self.score - other_player.score

        bid_probability = 30

        # Adjusting based on the score
        if decision_help < 0:
            bid_probability += 25
        elif decision_help > 0:
            bid_probability -= 15

        bid_probability += len(cards_on_table) * 5
        bid_probability = max(1, min(bid_probability, 100))

        self.bid_probability = bid_probability

        # Making the final decision
        decision = random.randint(1, 100)

        # SELECTING PHASE
        if selecting:
            return decision <= bid_probability

        # BIDDING PHASE
        print("CPU active:", self in bidding.active)

        next_player = bidding.next_player()

        if next_player is not None:
            print("Next player:", next_player.name)
        else:
            print("No active players")

        if self not in bidding.active:
            return False

        if self is not bidding.next_player():
            return False

        valid_bids = bidding.valid_bids()

        if len(valid_bids) == 0:
            if self != bidding.high_bidder:
                bidding.pass_turn(self)
            return False

        if decision <= bid_probability:
            amount = random.choice(valid_bids)
            final_bid = bidding.place_bid(self, amount)
            print(f"Bid: {final_bid}")
            return True
        
        if self == bidding.high_bidder:
            return True

        else:
            if self != bidding.high_bidder:
                bidding.pass_turn(self)

            return False
        
       
    def place_wager(self, cards_on_table):
        wager_amount = random.randint(1,cards_on_table)
          
        return wagering.place_wager(wager_amount, cards_on_table)
        
    

       
    
    
    def CPU_decision(self, other_player, round_count):
        #algorithm goes here 
        weights = []
        for card in self.hand: 
            if round_count == 0:
                
                if card.card_type == "Safe":
                    weight = 50
                elif card.card_type == "Negative":
                    weight = 40
                elif card.card_type == "Double":
                    weight = 25
            if round_count != 0:
                if self.score <= other_player.score:
                    if card.card_type == "Safe":
                        weight = 60
                    elif card.card_type == "Negative":
                        weight = 15
                    elif card.card_type == "Double":
                        weight = 70             
                if self.score > other_player.score:
                    if card.card_type == "Safe":
                        weight = 40
                    elif card.card_type == "Negative":
                        weight = 75
                    elif card.card_type == "Double":
                        weight = 15
            weights.append(weight)
        return weights

