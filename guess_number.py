import random

def guess_the_number():
    print("=" * 40)
    print("🎮 Guess the Number Game")
    print("=" * 40)
    print("I am thinking of a number between 1 and 100.")
    print("Try to guess it!\n")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        user_input = input("Enter your guess: ")

        if not user_input.isdigit():
            print("❌ Please enter a valid number.\n")
            continue

        guess = int(user_input)
        attempts += 1

        if guess < secret_number:
            print("🔼 Too low! Try again.\n")
        elif guess > secret_number:
            print("🔽 Too high! Try again.\n")
        else:
            print(f"🎉 Correct! You guessed the number in {attempts} attempts.")
            break


if __name__ == "__main__":
    guess_the_number()

