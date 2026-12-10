import random
import card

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
   

        
    def select_card(self, round_count, other_player):
        temp_hand = []
        for card in self.hand: 
            if card.card_type == "Safe":
                base_weight = 50
                temp_hand.append (base_weight)
            if card.card_type == "Negative":
                base_weight = 40
                temp_hand.append (base_weight)
            if card.card_type == "Double":
                base_weight = 25
                temp_hand.append (base_weight)
        if self.score <= other_player.score:
            for base_weight in temp_hand:
                if base_weight < 40:
                    base_weight += 50
                else:
                    base_weight -= 15
        if self.score > other_player.score:
            for base_weight in temp_hand:
                if base_weight == 40:
                    base_weight += 10
                if base_weight < 40:
                    base_weight -= 15
                    


        if round_count == 0:
            selection = random.choice(self.hand)
            self.hand.remove(selection)
            self.played_cards.append(selection)      
            return selection              
        if round_count != 0: 
            if self.score <= other_player.score:
                selection = random.choice(self.hand) #weights=[50,50,25,75])[0]
                self.hand.remove(selection)
                self.played_cards.append(selection)      
                return selection   
            if self.score > other_player.score:
                selection = random.choice(self.hand) #weights=[50,50,75,25])[0]
                self.hand.remove(selection)
                self.played_cards.append(selection)      
                return selection 
    
    
    def CPU_decision():
        #algorithm goes here 
        pass