import random

def start_game():
    # Initialize game variables
    secret_number = random.randint(1, 100)
    attempts = 0
    
    print("====================================")
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    print("====================================")

    # Game Control Flow
    while True:
        # Input validation and exception handling
        try:
            user_input = input("\nEnter your guess: ")
            guess = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a valid whole number.")
            continue

        attempts += 1

        # Conditional logic
        if guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"\nCorrect! You found the number in {attempts} attempts.")
            break

if __name__ == "__main__":
    start_game()