import random
import card

class Player:
    def __init__(self, name, score=0, eliminated=False):
        #Represents a human player in the game.
        #Primary Author: Sammy Joseph
        #Techniques: optional parameters and/or keyword arguments


        self.name = name
        self.hand = ["Safe", "Safe", "Negative", "Double"]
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

        print(self.hand)
        while True:
            try:
                selection = int(input(f"Please choose the card number you would like to play from your hand: {self.hand}"))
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
    
    def __init__(self):
        #Techniques: super()
        super()
        
    def select_card():
        pass
    
    def CPU_decision():
        #algorithm goes here 
        pass

Player1 = Player("Brian", 15)