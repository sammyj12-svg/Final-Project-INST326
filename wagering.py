# Patrick Conron - wagering phase
#
# After bidding, the highest bidder picks a wager: how many points they risk.
# The wager is capped at the number of cards on the table.
# The bidder then reveals cards in order, looking for the bid number of safe cards.
#   - success:  they find enough safe cards before any negative. They gain the wager.
#   - negative: a negative card shows up first. They lose the wager and one random card.
#   - short:    the cards run out before enough safe cards are found. They lose the wager.
#
# Techniques: optional parameters, conditional expressions, and f-strings with expressions.


class WagerError(ValueError):
    # Raised when a wager is outside the allowed range.
    pass


def valid_wagers(cards_on_table):
    # Every whole-point wager from 1 up to the number of cards on the table.
    return list(range(1, cards_on_table + 1))


def place_wager(amount, cards_on_table):
    # Checks the wager against the allowed range and returns it.
    # Primary Author: Patrick Conron
    if amount not in valid_wagers(cards_on_table):
        raise WagerError(f"wager must be between 1 and {cards_on_table}")
    return amount


def reveal_cards(cards, bid):
    # Reveals cards in order. Returns "success", "negative", or "short".
    # Primary Author: Patrick Conron
    safe_found = 0
    for card in cards:
        card.flipped = True
        if card.card_type.lower() == "negative":
            return "negative"
        if card.card_type.lower() == "safe":
            safe_found += 1
        if safe_found == bid:
            return "success"
    return "short"


def doubles_revealed(cards):
    # Counts the Double cards face up after a reveal. Pass only the cards for this reveal.
    # Primary Author: Patrick Conron
    return sum(1 for card in cards if card.flipped and card.card_type.lower() == "double")


def resolve_wager(player, wager, outcome, doubles=0):
    # Updates the player's score (and hand, on a negative reveal) for the outcome.
    # Returns the points gained or lost.
    # Primary Author: Patrick Conron
    if outcome == "success":
        gain = wager * 2 ** doubles
        player.score += gain
        return gain
    if outcome == "negative":
        player.score -= wager
        player.remove_card()
        return -wager
    player.score -= wager
    return -wager
