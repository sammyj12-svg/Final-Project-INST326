import random


class Player:
    def __init__(self, name, score, eliminated=False):
        self.name = name
        self.hand = ["Safe", "Safe", "Negative", "Double"]
        self.played_cards = []
        self.score = score
        self.eliminated = eliminated
        
    def __str__(self):
        return f"Name:{self.name} Score:{self.score} Hand:{self.hand}"
    
    def select_card (self):
        print(self.hand)
        while True:
            try:
                selection = int(input(f"Please choose the card number you would like to play from your hand: {self.hand}"))
                if 0 <= selection < len(self.hand):
                    selected_card = self.hand.pop(selection)
                    self.played_cards.append(selected_card)      
                    return selected_card 
                
            except ValueError: 
                print ("Please enter a valid card in your hand")

    def remove_card(self): 
        #For if you fail a bid
        if len(self.hand) != 0: 
            card_lost = random.choice(self.hand)
            self.hand.remove(card_lost)
            print(f"you lost a {card_lost} card")
        else:
            self.eliminated = True
            print("You have been eliminated")
            
    
class Card:
    def __init__(self, card_type, points, flipped=False):
        self.card_type = card_type
        self.points = points
        self.flipped = flipped
    
    def flip_card(self):
        self.flipped = True
        return print(self.card_type)
        
class CPU (Player):
    def __init__(self):
        super()
        
    def select_card():
        pass
    
    def CPU_decision():
        #algorithm goes here 
        pass

Player1 = Player("Brian", 15)