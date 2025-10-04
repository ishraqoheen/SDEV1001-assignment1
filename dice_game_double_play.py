# SDEV 1001 - Assignment 1, Part 2
# Author: [Ishraq Oheen]
# Date: [29/09/2025]

# The rolls are fixed to 1 to match the assignment examples.
first_dice_roll = 1
second_dice_roll = 1

print("Welcome to the Dice Game, you can choose to play twice!")

wants_to_play = input("Would you like to play? (yes/no) ")
winnings = 0

if wants_to_play == "yes":
    bet_str = input("How much would you like to bet? (enter an integer less than or equal to 100) ")
    bet = int(bet_str)

    if bet > 100:
        print("Sorry, bet is too much. Game Over.")
    else:
        print(f"If you guess correctly you win {bet * 2}")
        guess_str = input("A six sided die will be rolled. Guess the number? (1-6) ")
        guess = int(guess_str)

        # First round result
        if guess == first_dice_roll:
            winnings = bet * 2
            print(f"Congratulations, you won {winnings}")
            
            # Ask to play again after a win
            play_again = input(f"We can play again if you bet {bet * 2}? (yes/no) ")
            if play_again == "yes":
                second_guess_str = input("You know the game, guess the die number? (1-6) ")
                second_guess = int(second_guess_str)
                if second_guess == second_dice_roll:
                    print(f"Lucky you, two wins! Total winnings {winnings + (bet * 4)}")
                else:
                    print("Won first bet, but lost second bet. You are even.")
            else:
                 print(f"Thank you, you won {winnings}")
        else:
            winnings = -bet
            print(f"You lost {bet}")
            
            # Ask to play again after a loss
            play_again = input(f"We can play again if you bet {bet * 2}? (yes/no) ")
            if play_again == "yes":
                second_guess_str = input("You know the game, guess the die number? (1-6) ")
                second_guess = int(second_guess_str)
                if second_guess == second_dice_roll:
                     print(f"Lost first bet, but won second bet! Total winnings {winnings + (bet * 4)}")
                else:
                     print(f"You lost both bets. Total loss {abs(winnings) + (bet * 2)}")
            else:
                print(f"Fine! You lost {abs(winnings)}")

elif wants_to_play == "no":
    print("Okay you don't want to play. Game Over.")
else:
    print("Invalid input. Game Over.")