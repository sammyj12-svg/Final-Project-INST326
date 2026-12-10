class Card:
    #Represents a card in game
    def __init__(self, card_type, points, flipped=False):
    #Primary Author: Sammy Joseph 

        self.card_type = card_type
        self.points = points
        self.flipped = flipped
    def __repr__(self):
        return self.card_type

    def flip_card(self):
        #Primary Author: Sammy Joseph 
        self.flipped = True
        return print(self.card_type)
    
    def safe_card (self, player):
        #Primary Author: Sammy Joseph 
        self.points = 1
        if self.flipped == True:
            player.round_score += 1

    def neg_card (self, player):
        #Primary Author: Sammy Joseph 

        if self.flipped == True:
            player.remove_card()
        #some sort of end round function
        
    def double_card (self, player):
        #Primary Author: Sammy Joseph 

        self.points = 2
        if self.flipped == True:
            player.round_score += 2