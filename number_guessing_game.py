# Number Guessing Game
# The computer picks a random number between 1 and 100.
# Keep guessing until you find it - hints will help you.

import random


def main():
    secret_number = random.randint(1, 100)
    attempts = 0

    print("=== Number Guessing Game ===")
    print("I have picked a number between 1 and 100. Try to guess it!")

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess > secret_number:
            print("Too high! Try a smaller number.")
        elif guess < secret_number:
            print("Too low! Try a bigger number.")
        else:
            print(f"Correct! The number was {secret_number}.")
            print(f"You guessed it in {attempts} attempts.")
            break


if __name__ == "__main__":
    main()
