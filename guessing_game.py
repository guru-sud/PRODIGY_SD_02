import random


def main():
    print("=" * 40)
    print("       NUMBER GUESSING GAME")
    print("=" * 40)
    print("\nI'm thinking of a number between 1 and 100.")
    print("Can you guess it?\n")

    number_to_guess = random.randint(1, 100)
    attempts = 0
    guessed_correctly = False

    while not guessed_correctly:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Invalid input! Please enter a number.\n")
            continue

        attempts += 1

        if guess < 1 or guess > 100:
            print("Please guess a number between 1 and 100.\n")
        elif guess < number_to_guess:
            print("Too low! Try again.\n")
        elif guess > number_to_guess:
            print("Too high! Try again.\n")
        else:
            guessed_correctly = True
            print(f"\nCongratulations! You guessed it right!")
            print(f"The number was {number_to_guess}.")
            print(f"It took you {attempts} attempt(s) to win!")

    play_again = input("\nPlay again? (y/n): ").strip().lower()
    if play_again == 'y':
        print()
        main()
    else:
        print("\nThanks for playing!")


if __name__ == "__main__":
    main()