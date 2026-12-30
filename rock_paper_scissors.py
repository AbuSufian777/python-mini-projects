import random

CHOICES = ["rock", "paper", "scissors"]
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def round_winner(player, computer):
    if isinstance(player, str):
        player = player.strip().lower()
    if isinstance(computer, str):
        computer = computer.strip().lower()
    if player not in CHOICES or computer not in CHOICES:
        raise ValueError("Choice must be rock, paper or scissors.")
    if player == computer:
        return "tie"
    if BEATS[player] == computer:
        return "player"
    return "computer"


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

        winner = round_winner(player, computer)
        if winner == "tie":
            print("It is a tie.")
        elif winner == "player":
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
