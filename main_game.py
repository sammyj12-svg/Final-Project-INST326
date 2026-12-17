
import card
import Playerr
import bidding
import wagering
import scoring


class Game:
     #Primary Author: Sammy Joseph

    def __init__(self, players, current_round, current_bid, winning_score):
        self.players = players
        self.current_round = current_round
        self.current_bid = current_bid
        self.winning_score = winning_score

    def create_deck(self, player):
     #Primary Author: Sammy Joseph

        player.hand = [
            card.Card("Safe", 1, flipped=False),
            card.Card("Safe", 1, flipped=False),
            card.Card("Negative", 0, flipped=False),
            card.Card("Double", 2, flipped=False)
        ]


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
        #Calls resolve_wager() to update the winning bidder's score based on the outcome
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
        """Determine whether a player has won the game.
        Primary author: Thomas Chu
        Required technique: 8 - List comprehension
        """
        active_players = [player for player in self.players if not player.eliminated]

        if len(active_players) == 1:
            return active_players[0]

        return scoring.check_winner(
            active_players, self.winning_score
        )

    # THE selecting phase during the game
    #Primary Author: Sammy Joseph
    def selecting_phase(self, player, cpu):
        #Creates an empty list to store the cards played during the round.
        cards_on_table = []

        continue_turn = True

        while continue_turn == True:
            # printing each player's hand
            print(f"{player.name}'s hand: {player.hand}")
            print(f"{cpu.name}'s hand: {cpu.hand}") #Temporary

            # player gonna select and play a card
            selected_card = player.select_card()
            cards_on_table.append(selected_card)

            # cpu gonna select and play a card
            selected_card = cpu.select_card(self.current_round, player)
            cards_on_table.append(selected_card)

            # bidding object and option are created
            bid_active = input("Would you like to bid?: Y or N ")

            # if the player wants to bid we get out of the loop
            if bid_active.upper() == "Y":
                continue_turn = False


            # if the player does not want to bid it passes their turn and asks the CPU
            elif bid_active.upper() == "N":
                cpu_decision = cpu.CPU_bidding_decision(None, cards_on_table, player, selecting=True)
                if cpu_decision:
                    print("THE CPU HAS DECIDED TO BID") #TEMP
                    continue_turn = False
            else:
                print("Please enter Y or N.")
        #Creates a Bidding object using both players and the number of cards on the table.
        bid = bidding.Bidding([player, cpu], len(cards_on_table))
        #Returns the cards on the table and the bidding object for use in the next phase.
        return cards_on_table, bid

    #the bidding phase during the game
    #Primary Author: Sammy Joseph
    def bidding_phase(self, player, cpu, bid, cards_on_table):
       # Continues running while the bidding phase is unfinished.
        while not bid.is_finished():
            #Determines which player has the next turn using the next_player() method
            #Checks whether the human player or CPU is currently supposed to act
            current_player = bid.next_player()
            if current_player is None:
                break
            if current_player == player:
                print(f"Valid bids: {bid.valid_bids()}")
                bid_active = input("Would you like to bid?: Y or N ")
                if bid_active.upper() == "Y":
                    try:
                       # If the human player bids, asks for an amount and submits it to the place_bid() method.
                        amount = int(input("How many safecards?"))
                        bid.place_bid(player, amount)
                        print(f"{player.name} bid {amount}")

                    except bidding.BiddingError as error:
                        print(error)
                elif bid_active.upper() == "N":
                    try:
                        bid.pass_turn(player)
                        print(f"{player.name} passed.")

                    except bidding.BiddingError as error:
                        print(error)
            elif current_player == cpu:

                cpu_decision = cpu.CPU_bidding_decision(
                    bid, cards_on_table, player
                )

                if cpu_decision:
                    print(f"CPU bid {bid.current_bid}")
                else:
                    print("CPU passed.")
        winner = bid.winner()

        if winner is not None:
            print(f"{winner.name} won the bidding!")
            return winner

        else:
            print("Nobody placed a bid.")
            return None
    #Primary Author: Sammy Joseph
    def wagering_phase(self, player, cpu, bid, cards_on_table, winner):
        #Purpose: Manages the wagering phase, where the winning bidder chooses how many points to risk before the cards are revealed.
        # checks if anyone won the bidding
        if winner is None:
            print("No wagering phase.")
            return None

        if winner == player:
            while True:
                try:
                    print(f"Valid wagers: {wagering.valid_wagers(len(cards_on_table))}")
                    amount = int(input("How many points would you like to wager?: "))

                    wager = wagering.place_wager(amount, len(cards_on_table))
                    break

                except ValueError as error:
                    print(error)
        else:
            wager = cpu.place_wager(len(cards_on_table))

        print(f"{winner.name} wagered {wager} points!")

        # Reveal the cards
        outcome = wagering.reveal_cards(cards_on_table, bid.current_bid)

        print(f"Outcome: {outcome}")

            #  the winner's score
        points = wagering.resolve_wager(winner, wager, outcome)

        print(f"{winner.name}'s score changed by {points} points.")
        print(f"{winner.name}'s new score: {winner.score}")

        return outcome
        
                

            


def main():
    #Primary Author: Sammy Joseph
    player_name = input("Please type your name for the round: ")
    Player1 = Playerr.Player(player_name, 0, eliminated=False)
    CPUbro = Playerr.CPU("CPU1", 0, eliminated=False)
    game = Game([Player1, CPUbro], 0, 0, 15)

    game.create_deck(Player1)
    game.create_deck(CPUbro)
    cards_on_table, bid = game.selecting_phase(Player1, CPUbro)
    winner = game.bidding_phase(Player1, CPUbro, bid, cards_on_table)
    game.wagering_phase(Player1, CPUbro, bid, cards_on_table, winner)
    game.check_winner()
if __name__ == "__main__":
    #Primary Author: Sammy Joseph

    main()
