# AI Notes

## Project: Number Guessing Game

**AI Tool Used:** GitHub Copilot

**Programming Language:** Python

This document records only the AI suggestions that were accepted and included in the final project.

### 1. Random Number Generation

**Accepted suggestion:**
```python
secret_number = random.randint(1, 100)
```

**What it does:** The `random` module generates an integer from 1 through 100.

**Why it is useful:** It gives the player a different secret number instead of using the same number every time.

**What I learned:** I learned how to import the `random` module and use `randint()` to select a random number within a range.

### 2. User Input Collection

**Accepted suggestion:**
```python
guess = int(input("Enter your guess (1-100): "))
```

**What it does:** It displays a prompt and reads the player's guess as an integer.

**Why it is useful:** The game needs a number from the player to compare with the secret number.

**What I learned:** I learned that `input()` returns text and that `int()` converts valid text into an integer.

### 3. If-Else Conditions

**Accepted suggestion:**
```python
if guess > secret_number:
    print("Too high! Try again.")
elif guess < secret_number:
    print("Too low! Try again.")
else:
    print("Congratulations! You guessed the number.")
```

**What it does:** It compares the guess with the secret number and shows a matching message.

**Why it is useful:** If-else statements let the program decide what to do for high, low, and correct guesses.

**What I learned:** I learned how to use `if`, `elif`, and `else` for a sequence of simple decisions.

### 4. While Loop

**Accepted suggestion:**
```python
while True:
    guess = get_guess()
```

**What it does:** It repeats the guessing process until the player guesses correctly.

**Why it is useful:** The player may need several guesses, so the loop keeps the game running automatically.

**What I learned:** I learned that a `while` loop repeats code and that `break` can stop it when a condition is met.

### 5. Input Validation

**Accepted suggestion:**
```python
try:
    guess = int(input("Enter your guess (1-100): "))
except ValueError:
    print("Invalid input. Please enter a whole number.")
```

**What it does:** It prevents text such as "hello" from stopping the program and asks for valid input again.

**Why it is useful:** It makes the game easier to use and prevents common conversion errors.

**What I learned:** I learned how `try` and `except` handle invalid input and how to check that a number is in the allowed range.

### 6. Attempt Counter

**Accepted suggestion:**
```python
attempts = 0
attempts += 1
```

**What it does:** It starts an attempt count at zero and adds one after every valid guess.

**Why it is useful:** It tells the player how many valid guesses were needed to find the number.

**What I learned:** I learned how to create a counter and increase it with `+=`.

### 7. Play-Again Feature

**Accepted suggestion:**
```python
play_again = input("Would you like to play again? (yes/no): ").strip().lower()
```

**What it does:** It asks whether the player wants another game and accepts yes/no answers after spaces are removed and letter case is ignored.

**Why it is useful:** The player can continue playing without restarting the Python file.

**What I learned:** I learned how to repeat a complete program section and how `strip()` and `lower()` make text input more flexible.
