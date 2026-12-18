# Final-Project-INST326
Repository for the final project group 1c for INST326

## Project Overview

Our INST326 final project is a Python-based card game inspired by Skull & Roses. The game uses elements such as strategy, risk taking, bidding, and wagering. The main idea is for players to decide which cards to play, how much they want to bid with those cards, and the points they are willing to risk based on their confidence. 

We decided to introduce our own version for this game and have rules/systems such as a point scoring system and different card types. We also implemented CPU opponent that makes decisions based on the current round and player scores.

## Repository Files

- main_game.py: Sets up the game and manages gameplay.
- Playerr.py: Contains the Player and CPU classes and their methods.
- card.py: Defines the different card types and their behavior.
- bidding.py: Handles bidding, passing, and bidding turns.
- wagering.py: Handles wagers, card reveals, and challenge outcomes.
- scoring.py: Tracks player scores and determines the winner.
- place_card_additions.py: Contains earlier card placement methods.
- test_bidding.py: Tests the bidding functionality.
- test_game_methods.py: Tests score calculation, passing turns, and winner determination.
- test_place_card.py: Tests card placement functionality.
- test_scoring.py: Tests scoring and winning conditions.
- test_wagering.py: Tests wagering and challenge outcomes.
- README.md: Provides project documentation and instructions.
- contributions.csv: Documents each group member's contributions.
- __pycache__/: Stores automatically generated Python bytecode.
- .DS_Store: Stores automatically generated macOS metadata.
- test_cpu_decision.py: Tests the CPU's card selection decision-making algorithm.

## Running the Program

Python 3 has to be installed to run the game. Download or clone the repository and open the project folder in a terminal.

Run the following command:

python3 main_game.py

The program will ask the user to enter their name and begin the card selection phase.

## Game Rules and Instructions

Each player starts with four cards:
- Two Safe cards
- One Negative card
- One Double card

During the card selection, the player selects a card by entering its index, starting at 0. The CPU then does the same. 

The player is asked whether they would like to begin bidding. Type Y for yes or N for no.

The intended bidding phase allows players to increase their bids or pass. The highest bidder then places a wager and attempts to reveal the required number of Safe cards without revealing a Negative card.

A successful challenge increases player's score by the wager amount. An unsuccessful challenge does the opposite, decreases the player's score. Revealing a Negative card also loses you a card.

The intended winning condition is to reach 15 points or become the last remaining active player.

## Significant Original Algorithm

Our significant original algorithm is the CPU card selection decision-making algorithm, implemented through the CPU_decision() method in Playerr.py.

The algorithm assigns different weights to each card in the CPU's hand based on the current round and the CPU's score compared to its opponent's score.

| Game Condition | Safe | Negative | Double |
|---|---:|---:|---:|
| First round | 50 | 40 | 25 |
| Later rounds, CPU tied or behind | 60 | 15 | 70 |
| Later rounds, CPU ahead | 40 | 75 | 15 |

These weights determine the chances each card is to be selected. The CPU adjusts its strategy depending on the current game conditions.

The supporting CPU.select_card() method uses these weights with Python's random.choices() function to select a card, remove it from the CPU's hand, and add it to its played cards.

## Testing

### Automated Testing Setup

Install Pytest using the following command:

python3 -m pip install pytest

From the repository's root directory, run:

python3 -m pytest


### Automated Test Inventory

**test_bidding.py**
- `test_valid_bids_are_limited_by_cards_on_table`: Checks that bids are limited by the number of cards on the table.
- `test_bid_within_range_is_accepted`: Checks that a valid bid is accepted.
- `test_bid_above_cards_on_table_is_rejected`: Checks that a bid exceeding the number of cards is rejected.
- `test_bid_must_beat_current_bid`: Checks that a new bid must be higher than the current bid.
- `test_out_of_turn_bid_is_rejected`: Checks that players cannot bid out of turn.
- `test_passed_player_is_removed_and_skipped`: Checks that players who pass are removed from active bidding.
- `test_high_bidder_cannot_pass`: Checks that the highest bidder cannot pass.
- `test_last_bidder_wins_when_others_pass`: Checks that the remaining bidder wins when everyone else passes.
- `test_everyone_passing_means_no_winner`: Checks that there is no bidding winner if everyone passes.
- `test_cpu_ahead`: Checks the CPU's card weights when its score is higher than the player's score.
- `test_cpu_tied`: Checks the CPU's card weights when both players have equal scores.

**test_game_methods.py**
- `test_calculate_score_success`: Checks that a successful challenge increases the player's score.
- `test_calculate_score_failure`: Checks that an unsuccessful challenge decreases the player's score.
- `test_calculate_score_invalid_wager`: Checks that a wager of zero raises an error.
- `test_pass_turn`: Checks that a player is removed from active bidding and the turn moves to the next player.
- `test_check_winner_target_score`: Checks that a player reaching 15 points wins.
- `test_check_winner_no_winner`: Checks that there is no winner when both active players are below 15 points.
- `test_check_winner_elimination`: Checks that the last remaining active player wins.

**test_place_card.py**
- `test_each_player_can_place_all_cards`: Tests whether players can place all cards from their hands.
- `test_card_moves_from_hand_to_table`: Tests whether a selected card moves from the player's hand to their played cards.
- `test_placing_card_not_in_hand_raises`: Tests whether placing a card that is not in the player's hand raises an error.
- `test_cpu_override_uses_super`: Tests the CPU's card placement behavior.

**test_scoring.py**
- `test_calculate_score_maps_names_to_scores`: Checks that player names are correctly mapped to their scores.
- `test_no_winner_below_target`: Checks that there is no winner when players are below the target score.
- `test_player_reaching_target_wins`: Checks that a player reaching the target score wins.
- `test_higher_score_wins_when_both_reach_target`: Checks that the player with the higher score wins when both reach the target.
- `test_tie_at_top_has_no_winner`: Checks that a tie at the highest qualifying score returns no winner.
- `test_eliminated_player_cannot_win`: Checks that eliminated players cannot win.

**test_wagering.py**
- `test_valid_wagers_capped_by_cards_on_table`: Checks that wagers are limited by the number of cards on the table.
- `test_wager_in_range_is_accepted`: Checks that a valid wager is accepted.
- `test_wager_above_cards_on_table_is_rejected`: Checks that a wager exceeding the allowed amount is rejected.
- `test_zero_wager_is_rejected`: Checks that a wager of zero is rejected.
- `test_reveal_succeeds_with_enough_safe_cards`: Checks that revealing enough Safe cards results in success.
- `test_reveal_hits_negative_first`: Checks that revealing a Negative card results in failure.
- `test_reveal_runs_out_of_cards`: Checks that revealing too few Safe cards results in an unsuccessful challenge.
- `test_success_adds_wager_to_score`: Checks that a successful challenge adds the wager amount to the player's score.
- `test_short_reveal_subtracts_wager_and_keeps_cards`: Checks that an unsuccessful challenge subtracts points without removing a card.
- `test_negative_reveal_subtracts_wager_and_removes_a_card`: Checks that revealing a Negative card subtracts points and removes a card.


### Current Testing Results

| Test File | Passed | Failed |
|---|---:|---:|
| test_bidding.py | 9 | 0 |
| test_cpu_decision.py | 2 | 0 |
| test_game_methods.py | 7 | 0 |
| test_place_card.py | 0 | 4 |
| test_scoring.py | 6 | 0 |
| test_wagering.py | 10 | 0 |
| **Total** | **34** | **4** |

### Manual Testing

**Manual Test 1: Valid Card Selection**

- Input: Entered Thomas as the player name, selected card index 0, and entered N when asked to bid.
- Expected result: The game accepts the card selection and allows the CPU to make a bidding decision.
- Actual result: The game accepted the card selection and output was "THE CPU HAS DECIDED TO BID."
- Status: Passed for card selection and CPU bidding decision. The game ended before the full bidding phase.

**Manual Test 2: Invalid Card Selection**

- Input: Entered Thomas as the player name and selected card index 9.
- Expected result: The game rejects the invalid card number and asks the player to select another card.
- Actual result: The game displayed "Please select a valid card number" and asked the player to choose another card.
- Status: Passed.


### Known Test Failures

Four tests in test_place_card.py currently fail because they reference a place_card() method that is not present in the Player or CPU classes. The current implementation handles card selection and placement through select_card().

### Known Limitations

The current version contains the individual methods for bidding, wagering, scoring, and winner determination. However, these components are not yet fully integrated into the main gameplay loop.

The Double card's scoring behavior also needs to be fully integrated into the challenge resolution process.

## Annotated Bibliography

Marly, H. (2011). *Skull & Roses* [Game rulebook]. Éditions Lui-même.
https://www.skull-and-roses.com/pdf/Skull_rules_Us.pdf

Our game was inspired by the rulebook used in the original Skull & Roses game. This source helped us understand the mechanics we use in our game like original card placement, bidding, card revealing. We used these mechanics by introducing point system and different card types. We also introduced a CPU playing against Player. 

## Group Contributions
[https://github.com/sammyj12-svg/Final-Project-INST326/blob/05649d4ac34861dc661a5aec98ea8455f1d31a68/contributions%20-%20Sheet1.csv]()
