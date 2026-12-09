# Patrick Conron - place_card() additions for Playerr.py
#
# Paste the two methods below into the classes shown. Nothing that already
# exists needs to change. Both methods are additive.
#
# Techniques covered:
#   - Method overriding and super() (CPU.place_card calls Player.place_card)
#   - Conditional expressions and f-strings with expressions (Player.place_card)


# ---- Add inside class Player (after select_card) ----

def place_card(self, selected_card):
    # Moves a card that is already in hand onto the table (played_cards).
    # select_card() chooses the card; place_card() puts it down.
    # Primary Author: Patrick Conron
    if selected_card not in self.hand:
        raise ValueError(f"{selected_card.card_type} card is not in {self.name}'s hand")
    self.hand.remove(selected_card)
    self.played_cards.append(selected_card)
    status = "face down" if not selected_card.flipped else "face up"
    print(f"{self.name} placed a card {status}")
    return selected_card


# ---- Add inside class CPU (after its select_card) ----

def place_card(self, selected_card):
    # Overrides Player.place_card to reuse the base behavior, then adds the CPU's
    # own message so the player can see the CPU acted.
    # Primary Author: Patrick Conron
    placed = super().place_card(selected_card)
    print(f"CPU {self.name} played its card.")
    return placed
