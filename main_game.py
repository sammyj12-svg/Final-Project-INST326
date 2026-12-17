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
    def distribute_cards(self, starting_deck):
        #Primary author: Cindy Elias Reyes
        #Tecnique: Sequence unpacking
        """ distributes a starting deck to each of the players and returns how
        many players got one
        
        Args:
            starting_deck: a sequence that contains 4 card objects.
            
        Returns:
            int: the total number of players who recieved cards.
        
        """
        c1, c2, c3, c4 = starting_deck
        
        for player in self.players:
            player.hand = [c1, c2, c3, c4]
        
        return len(self.players)
        
    def place_bid():
        #Primary author: Not Sammy
        pass
    def place_wager(self, player, proposed_wager, cards_on_table):
        #Primary author: Cindy Elias Reyes
        #Tecnique: Class Composition
        """ validate and apply a players point wager against the cards on the
        table
        
        Args:
            player: the player that is placing the wager
            proposed_wager: number of cards the player is trying to wager
            cards_on_table: total cards on the table and sets 
            the max limit for wagers
            
        Returns:
            tuple: (True, proposed_wager) if the wager is validated and applied
            (False, message) if otherwise.
        
        """
        min_wager = max(1, self.current_bid + 1)
        max_wager = cards_on_table
        
        if player.eliminated:
            return False, f"{player.name} has been eliminated and cannot wager."
        if min_wager <= proposed_wager <= max_wager:
            self.current_bid = proposed_wager
            return True, proposed_wager
        else:
            return False, f"Wager must be between {min_wager} and {max_wager} cards on table."
    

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
    