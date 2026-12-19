# Rock, paper, scissors game against the computer, first to win 3 rounds
import random

CHOICES = ["rock", "paper", "scissors"]
# Each key beats the value next to it
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def play():
    player_score = 0
    computer_score = 0

    while player_score < 3 and computer_score < 3:
        player = input("Choose rock, paper or scissors: ").strip().lower()
        if player not in CHOICES:
            print("Please type rock, paper or scissors.")
            continue

        computer = random.choice(CHOICES)
        print(f"Computer chose {computer}.")

        if player == computer:
            print("It is a tie.")
        elif BEATS[player] == computer:
            print("You win this round!")
            player_score += 1
        else:
            print("Computer wins this round.")
            computer_score += 1

        print(f"Score: you {player_score} - {computer_score} computer\n")

    if player_score == 3:
        print("Congratulations, you won the game!")
    else:
        print("The computer won the game. Better luck next time!")


if __name__ == "__main__":
    play()
