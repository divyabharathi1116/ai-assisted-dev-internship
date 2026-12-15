"""Number Guessing Game - Generated and improved from a structured coding prompt.

Generates a random number between 1 and 100, guides the player with
'Too high!' or 'Too low!' hints, counts valid attempts, and handles invalid inputs.
"""

import random


def play_game(secret_number=None):
    """Run one round of the 1-100 number guessing game."""
    if secret_number is None:
        secret_number = random.randint(1, 100)

    attempts = 0
    print("=== Number Guessing Game ===")
    print("I have picked a number between 1 and 100. Can you guess it?")

    while True:
        raw_guess = input("Enter your guess (1-100): ").strip()

        try:
            guess = int(raw_guess)
        except ValueError:
            print("Invalid input. Please enter a whole number between 1 and 100.")
            continue

        if not (1 <= guess <= 100):
            print("Out of range. Please enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed {secret_number} in {attempts} attempts.")
            return attempts


if __name__ == "__main__":
    play_game()
