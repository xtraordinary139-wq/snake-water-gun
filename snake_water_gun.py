"""A beginner Snake-Water-Gun game played in the console."""

import random

CHOICES = ["snake", "water", "gun"]


def find_winner(player, computer):
    """Return a short result for one round."""
    if player == computer:
        return "It's a tie!"

    if (player == "snake" and computer == "water") or \
       (player == "water" and computer == "gun") or \
       (player == "gun" and computer == "snake"):
        return "You win!"

    return "Computer wins!"


def main():
    print("Snake - Water - Gun")
    print("Choose snake, water, or gun. Type q to quit.\n")

    while True:
        player = input("Your choice: ").strip().lower()

        if player == "q":
            print("Thanks for playing!")
            break

        if player not in CHOICES:
            print("Please enter snake, water, gun, or q.\n")
            continue

        computer = random.choice(CHOICES)
        print(f"Computer chose: {computer}")
        print(find_winner(player, computer), "\n")


if __name__ == "__main__":
    main()

