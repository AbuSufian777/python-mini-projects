import random


def main():
    secret_number = random.randint(1, 100)
    attempts = 0

    print("=== Number Guessing Game ===")
    print("I have picked a number between 1 and 100. Try to guess it!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a whole number between 1 and 100.")
            continue
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue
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
