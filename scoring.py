# Patrick Conron - scoring and winner checks
# Kept in its own module so no teammate's code has to change.


def calculate_score(players):
    """Return a dict mapping each player's name to their current score."""
    return {player.name: player.score for player in players}


def check_winner(players, target_score):
    """Return the winning player, or None if nobody has won yet.

    A player wins once their score reaches target_score. Eliminated players
    cannot win. If two or more players are tied at the top, there is no
    winner yet, so None is returned.
    """
    leaders = [p for p in players if not p.eliminated and p.score >= target_score]
    if not leaders:
        return None
    best = max(p.score for p in leaders)
    top = [p for p in leaders if p.score == best]
    return top[0] if len(top) == 1 else None
