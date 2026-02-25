import random

# Step 1: Computer chooses randomly
options = ["rock", "paper", "scissors"]
computer = random.choice(options)

# Step 2: Get input from user
player = input("Enter rock, paper, or scissors: ").lower()

if player not in options:
    print("Invalid input! Please choose rock, paper, or scissors.")
else:
    print(f"Computer chose: {computer}")

    # Step 3: Compare choices
    if player == computer:
        print("It's a tie!")
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        print("You win!")
    else:
        print("Computer wins!")
