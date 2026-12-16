import card
import Playerr
import bidding
import wagering
import scoring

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
    def place_bid(self, bidding, player, amount):
        # Primary author: Patrick Conron

        return bidding.place_bid(player, amount)
    def place_wager(self, amount, cards_on_table):
        # Primary author: Patrick Conron
        return wagering.place_wager(amount, cards_on_table)
    
    def calculate_score(self, player, wager, outcome):
        """Update the player's score after a challenge."""
        if player not in self.players:
            raise ValueError("Player is not in the game")

        if outcome not in ["success", "negative", "short"]:
            raise ValueError("Invalid challenge outcome")

        if wager <= 0:
            raise ValueError("Wager must be positive")

        wagering.resolve_wager(player, wager, outcome)
        return player.score

    def pass_turn(self, bidding, player):
        """Allow a player to pass during bidding."""
        bidding.pass_turn(player)
        self.current_bid = bidding.current_bid

        if bidding.is_finished():
            return None

        return bidding.next_player()

    def check_winner(self):
        """Determine whether a player has won the game."""
        active_players = []

        for player in self.players:
            if not player.eliminated:
                active_players.append(player)

        if len(active_players) == 1:
            return active_players[0]

        return scoring.check_winner(
            active_players, self.winning_score
        )

def main(): 
    player_name = input("Please type your name for the round:")
    Player1 = Playerr.Player(player_name, 0, eliminated=False)
    CPUbro = Playerr.CPU ("CPU1", 0,eliminated=False)
    game = Game([Player1, CPUbro], 0, 0, 15)
    game.create_deck(Player1)
    game.create_deck(CPUbro)
    print (f"{Player1.name}'s hand: {Player1.hand}")

    Player1.select_card()
    CPUbro.select_card(0, Player1)
    
    print (f"{Player1.name}'s hand: {Player1.hand}")
    print(f"CPU's current hand: {CPUbro.hand}")
    
    Player1.select_card()
    CPUbro.select_card(1, Player1)
    print (f"{Player1.name}'s hand: {Player1.hand}")
    print(f"CPU's current hand: {CPUbro.hand}")
if __name__ == "__main__":
    main()

