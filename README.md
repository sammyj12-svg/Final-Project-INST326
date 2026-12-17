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


### Current Testing Results

| Test File | Passed | Failed |
|---|---:|---:|
| test_bidding.py | 9 | 0 |
| test_game_methods.py | 7 | 0 |
| test_place_card.py | 0 | 4 |
| test_scoring.py | 6 | 0 |
| test_wagering.py | 10 | 0 |
| **Total** | **32** | **4** |

### Manual Testing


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
