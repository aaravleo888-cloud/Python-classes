"""import random # importing random
playing = True
number = str(random.randint(0,9))

print("I will generate a number from 0 to 9, and you have to guess the number one digit at a time.")
print("This game ends when you get 1 hero!")
# Iterate loop until the condition is true
while playing:
    guess = input("Give me your best guess! \n")
    if number == guess:
        print("You win the game")
        print("The number was", number)
        break
    else:
        print("Your guess isn't quite right, try again. \n")"""

import random #Importing random module

while True:
    user_action = input("Enter a choice (rock, paper, scissors): ")
    possible_action = ["rock", "paper", "scissors"]
    # Using random function
    computer_action = random.choice(possible_action)
    print(f"\nYou chose {user_action}, Computer chose {computer_action}.\n")# Displays both outputs
    # What is selected by you and your computer

    # Conditions to check who won the game
    if user_action == computer_action:
        print(f"Both player selected {user_action}. It is a tie!" )
    elif user_action == "rock":
        if computer_action == "scissors":
            print("Rock smashes scissors! You win!")
        else:
            print("Paper covers rock. You lose")
    elif user_action == "scissors":
        if computer_action == "paper":
            print("Scissors cut paper! You win!")
        else:
            print("Rock smashes scissors, You lose.")
    elif user_action == "paper":
        if computer_action == "rock":
            print("Paper covers rock!, You win!")
        else:
            print("Scissors cuts paper, you lose!")
    # Take input to play again
    play_again = input("Play again? (y/n): ")
    if play_again != "y":
        break

"""import math
# Using ceil and floor function of math module
print("The floor and the ceil of 23.56 are: "+ str(math.ceil(23.56)) + ", "+ str(math.floor(23.56)))"""

