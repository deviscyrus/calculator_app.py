import random


MAX_ATTEMPTS = 7
BASE_MIN = 1
BASE_MAX = 100
RANGE_STEP = 50


def get_valid_guess(min_num: int, max_num: int) -> int:
    """Prompt until the user enters a valid integer within range."""
    while True:
        user_input = input(f"Enter your guess ({min_num}-{max_num}): ").strip()

        try:
            guess = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if guess < min_num or guess > max_num:
            print(f"Please enter a number between {min_num} and {max_num}.")
            continue

        return guess


def play_round(round_number: int) -> None:
    """Play one round with increasing range based on round number."""
    min_num = BASE_MIN
    max_num = BASE_MAX + (round_number - 1) * RANGE_STEP
    secret_number = random.randint(min_num, max_num)

    print(f"\nRound {round_number}")
    print(f"Guess the number between {min_num} and {max_num}.")
    print(f"You have {MAX_ATTEMPTS} attempts.")

    attempts_used = 0

    while attempts_used < MAX_ATTEMPTS:
        guess = get_valid_guess(min_num, max_num)
        attempts_used += 1

        if guess > secret_number:
            print("Too high")
        elif guess < secret_number:
            print("Too low")
        else:
            print(
                f"Correct! Congratulations, you guessed it in "
                f"{attempts_used} attempt(s)."
            )
            return

    print(f"Game Over. The correct number was {secret_number}.")


def ask_play_again() -> bool:
    """Return True if the player wants another round."""
    while True:
        choice = input("Do you want to play again? (y/n): ").strip().lower()
        if choice in {"y", "yes"}:
            return True
        if choice in {"n", "no"}:
            return False
        print("Invalid choice. Please enter 'y' or 'n'.")


def main() -> None:
    print("Welcome to the Number Guessing Game!")
    round_number = 1

    while True:
        play_round(round_number)

        if not ask_play_again():
            print("Thanks for playing!")
            break

        round_number += 1


if __name__ == "__main__":
    main()
