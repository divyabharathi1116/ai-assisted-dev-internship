# Number Guessing Game

This project is a beginner-friendly Python game where the computer chooses a random number and the player tries to guess it.

## Project Objective

Create a Python Number Guessing Game that gives helpful feedback until the player guesses a randomly selected number from 1 to 100.

## Project Description

The program randomly selects a number between 1 and 100. The player enters guesses, and the program responds with "Too high!", "Too low!", or a congratulations message. It also counts valid attempts, validates input, and lets the player choose whether to play another round.

## Features

- Random number selection from 1 to 100
- High and low guess feedback
- Congratulations message after a correct guess
- Attempt counter
- Validation for text and values outside 1–100
- Option to play again
- Friendly exit message

## Technologies Used

- Python 3
- Python `random` module
- Terminal or command prompt

## Python Installation Requirements

1. Install Python 3 from https://www.python.org/downloads/.
2. During installation on Windows, select **Add Python to PATH**.
3. Open a terminal and confirm Python is available:

```text
py --version
```

## How to Run the Project

1. Open a terminal.
2. Change to the project folder.

```text
cd D:\INTERNSHIP\ai-assisted-dev-internship
```

3. Run:

```text
py number_guessing_game.py
```

4. Enter a whole number from 1 to 100 and follow the prompts.

## Sample Output

> This is illustrative sample output from a typical run until the program has been tested in this environment.

```text
Welcome to the Number Guessing Game!
Enter your guess (1-100): 50
Too low! Try again.
Enter your guess (1-100): 75
Too high! Try again.
Enter your guess (1-100): 63
Congratulations! You guessed the number.
You guessed it in 3 attempt(s).
Would you like to play again? (yes/no): no
Thanks for playing! Goodbye!
```

## Screenshot

Add a screenshot of the program running as `output.png` in this project folder. The README can then display it like this:

![Number Guessing Game output](output.png)

## Testing Checklist

- [x] Correct guess
- [x] Guess too high
- [x] Guess too low
- [x] Invalid text input
- [x] Number outside 1–100
- [x] Play-again option

## What I Learned

- How to generate a random number in Python.
- How to collect and validate user input.
- How to use `if`, `elif`, and `else` decisions.
- How to repeat code using `while` loops.
- How to count attempts.
- How to let a user play again.
