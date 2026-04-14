import random
import json
import os

LEADERBOARD_FILE = "leaderboard.json"


def load_leaderboard():
    if os.path.exists(LEADERBOARD_FILE):
        try:
            with open(LEADERBOARD_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []


def save_leaderboard(leaderboard):
    with open(LEADERBOARD_FILE, "w") as file:
        json.dump(leaderboard, file, indent=4)


def show_leaderboard():
    leaderboard = load_leaderboard()
    if not leaderboard:
        print("\nNo leaderboard data available yet.\n")
        return

    print("\n===== LEADERBOARD =====")
    sorted_board = sorted(leaderboard, key=lambda x: x["score"], reverse=True)

    for index, entry in enumerate(sorted_board[:5], start=1):
        print(
            f"{index}. {entry['name']} | Difficulty: {entry['difficulty']} | "
            f"Score: {entry['score']} | Attempts Used: {entry['attempts_used']}"
        )
    print()


def get_difficulty():
    print("\nSelect Difficulty Level:")
    print("1. Easy   (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard   (1-200, 5 attempts)")

    while True:
        choice = input("Enter choice (1/2/3): ").strip()

        if choice == "1":
            return "Easy", 50, 10
        elif choice == "2":
            return "Medium", 100, 7
        elif choice == "3":
            return "Hard", 200, 5
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def calculate_score(max_attempts, attempts_used, hint_used):
    base_score = (max_attempts - attempts_used + 1) * 10
    if hint_used:
        base_score -= 10
    return max(base_score, 0)


def play_game():
    name = input("\nEnter your name: ").strip()
    if not name:
        name = "Player"

    difficulty, max_number, max_attempts = get_difficulty()
    secret_number = random.randint(1, max_number)
    attempts_used = 0
    hint_used = False

    print(f"\nWelcome, {name}!")
    print(f"I am thinking of a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts to guess it.")
    print("Type 'hint' if you want a hint. Hint reduces score.\n")

    while attempts_used < max_attempts:
        user_input = input(f"Attempt {attempts_used + 1}/{max_attempts} - Enter your guess: ").strip()

        if user_input.lower() == "hint":
            if not hint_used:
                hint_used = True
                if secret_number % 2 == 0:
                    print("Hint: The number is even.")
                else:
                    print("Hint: The number is odd.")
            else:
                print("You have already used your hint.")
            continue

        if not user_input.isdigit():
            print("Invalid input. Please enter a valid number.")
            continue

        guess = int(user_input)
        attempts_used += 1

        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            score = calculate_score(max_attempts, attempts_used, hint_used)
            print(f"\nCongratulations, {name}! You guessed the number in {attempts_used} attempts.")
            print(f"Your score: {score}")

            leaderboard = load_leaderboard()
            leaderboard.append({
                "name": name,
                "difficulty": difficulty,
                "score": score,
                "attempts_used": attempts_used
            })
            save_leaderboard(leaderboard)
            return

    print(f"\nGame Over! The correct number was {secret_number}.")


def main():
    print("===== NUMBER GUESSING GAME =====")

    while True:
        print("\nMenu:")
        print("1. Play Game")
        print("2. View Leaderboard")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            play_game()
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()