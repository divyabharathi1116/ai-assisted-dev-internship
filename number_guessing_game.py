# Number Guessing Game

import random


def get_guess():
    # Keep asking until the user enters a valid whole number from 1 to 100.
    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))

            if 1 <= guess <= 100:
                return guess
            else:
                print("Invalid guess. Please enter a number from 1 to 100.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def play_game():
    # The computer randomly chooses one number for this game.
    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = get_guess()
        attempts += 1

        if guess > secret_number:
            print("Too high! Try again.")
        elif guess < secret_number:
            print("Too low! Try again.")
        else:
            print("Congratulations! You guessed the number.")
            print("You guessed it in", attempts, "attempt(s).")
            break


def main():
    print("Welcome to the Number Guessing Game!")

    # Repeat the whole game when the player chooses to play again.
    while True:
        play_game()

        while True:
            play_again = input("Would you like to play again? (yes/no): ").strip().lower()

            if play_again in ("yes", "y"):
                print()
                break
            elif play_again in ("no", "n"):
                print("Thanks for playing! Goodbye!")
                return
            else:
                print("Please enter yes or no.")


if __name__ == "__main__":
    main()
