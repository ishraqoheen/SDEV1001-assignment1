# SDEV 1001 - Assignment 1, Part 1
# Author: [Ishraq Oheen]
# Date: [28/09/2025]

# The roll of the die is fixed to 1 to ensure the output matches the examples.
first_dice_roll = 1

print("Welcome to the Dice Game")

# Ask the user if they want to play.
wants_to_play = input("Would you like to play? (yes/no) ")

if wants_to_play == "yes":
    # Get the bet amount from the user.
    bet_str = input("How much would you like to bet? (enter an integer less than or equal to 100) ")
    bet = int(bet_str)

    # Check if the bet is valid.
    if bet > 100:
        print("Sorry, bet is too much. Game Over.")
    else:
        print(f"If you guess correctly you win {bet * 2}")
        # Get the user's guess.
        guess_str = input("A six sided die will be rolled. Guess the number? (1-6) ")
        guess = int(guess_str)
        
        # Check if the guess was correct.
        if guess == first_dice_roll:
            print(f"Congratulations, you won {bet * 2}")
        else:
            print(f"Sorry, you lost {bet}")

elif wants_to_play == "no":
    print("Okay you don't want to play. Game Over.")
else:
    # Handle any other input.
    print("Invalid input. Game Over.")