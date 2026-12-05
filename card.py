class Card:
    def __init__(self, card_type, points, flipped=False):
        self.card_type = card_type
        self.points = points
        self.flipped = flipped
    
    def flip_card(self):
        self.flipped = True
        return print(self.card_type)
    
    def safe_card (self, player):
        self.points = 1
        if self.flipped == True:
            player.round_score += 1

    def neg_card (self, player):
        if self.flipped == True:
            player.remove_card()
        #some sort of end round function
        
    def double_card (self, player):
        self.points = 2
        if self.flipped == True:
            player.round_score += 2