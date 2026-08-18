# Number Guessing Game

Number Guessing Game is a simple command-line game built with Python as part of the [number-guessing-game](https://roadmap.sh/projects/number-guessing-game) challenge from [roadmap.sh](https://roadmap.sh/).

## Introduction

Welcome to the Number Guessing Game! The computer generates a random number between 1 and 100, and the player has to guess the correct number within a limited number of attempts.

The game provides three difficulty levels: Easy, Medium, and Hard. Each difficulty level gives the player a different number of choices to guess the correct number.

## How to Run

1. **Clone the Repository:**

   `git clone https://github.com/hey-fahad/number-guessing-game.git`

2. **Navigate to the Project Directory:**

   `cd number-guessing-game`

3. **Run the Game:**

   `python number_guessing_game.py`

## How to Play

1. Run the Python program.
2. You will be presented with a welcome message and a prompt to select the difficulty level.
3. Choose the difficulty level by entering `1`, `2`, or `3`.
4. You can also enter the difficulty level by name: `easy`, `medium`, or `hard`.
5. The game will generate a random number between 1 and 100.
6. Enter your guess.
7. If your guess is incorrect, the game will tell you whether the correct number is higher or lower than your guess.
8. Continue guessing until you correctly guess the number or run out of choices.
9. After the game ends, you can choose whether to play again.

## Difficulty Levels

- **Easy**: 10 choices to guess the correct number.
- **Medium**: 7 choices to guess the correct number.
- **Hard**: 5 choices to guess the correct number.

The difficulty level can be selected using either its number or its name.

For example:

`1`

or:

`easy`

## Technical Details

This game is built using Python. The built-in `random` module is used to generate the random number.

The program is organized into functions for selecting the difficulty level and running the game.

### Requirements

- Python 3.x
- `random` module (built-in with Python)
- No external libraries are required

### Code Structure

The project contains the following files:

- `number_guessing_game.py`: Contains the complete game logic, including difficulty selection, random number generation, input validation, guessing logic, and replay functionality.
- `README.md`: Contains project documentation and instructions.

## Input Validation

The game handles invalid user input in the following cases:

- Invalid difficulty selections prompt the user to enter a valid choice.
- Non-numeric guesses are rejected.
- Guesses outside the range of 1 to 100 are rejected.
- Invalid guesses do not consume a choice.

## Project Page

[Number Guessing Game - roadmap.sh](https://roadmap.sh/projects/number-guessing-game)

## Author

- [Fahad](https://github.com/hey-fahad)
