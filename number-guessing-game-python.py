import random

def play_game():
    print("\nChoose difficulty:")
    print("1 - Easy")
    print("2 - Medium")
    print("3 - Hard")

    choice = input("Enter your choice (1, 2, 3): ")

    if choice == "1":
        max_number = 50
        max_attempts = 10
    elif choice == "2":
        max_number = 100
        max_attempts = 7
    elif choice == "3":
        max_number = 200
        max_attempts = 5
    else:
        print("Invalid choice. Defaulting to Medium.")
        max_number = 100
        max_attempts = 7

    secret_number = random.randint(1, max_number)
    attempts = 0

    print(f"\nYou have {max_attempts} attempts to guess the number.")

    while attempts < max_attempts:
        try:
            guess = int(input(f"Guess a number between 1 and {max_number}: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        attempts += 1
        remaining = max_attempts - attempts

        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            return

        print(f"Remaining attempts: {remaining}\n")

    print(f"❌ Game Over! The number was {secret_number}.")


# ---- Main loop ----
while True:
    play_game()
    play_again = input("\nDo you want to play again? (y/n): ").lower()
    if play_again != "y":
        print("Thanks for playing! ")
        break
