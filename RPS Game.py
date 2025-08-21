import random

def play_game():
    user_score = 0
    computer_score = 0

    print("Welcome to Rock, Paper, Scissors Game!")
    print("Rules: Rock beats Scissors, Scissors beat Paper, Paper beats Rock.\n")

    while True:
        # User input
        user_choice = input("Enter your choice (rock, paper, scissors): ").lower()

        if user_choice not in ["rock", "paper", "scissors"]:
            print("Invalid choice! Please choose rock, paper, or scissors.\n")
            continue

        # Computer random choice
        computer_choice = random.choice(["rock", "paper", "scissors"])

        # Show choices
        print(f"You chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        # Determine winner
        if user_choice == computer_choice:
            print("It's a tie!\n")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "scissors" and computer_choice == "paper") or \
             (user_choice == "paper" and computer_choice == "rock"):
            print("You win this round!\n")
            user_score += 1
        else:
            print("Computer wins this round!\n")
            computer_score += 1

        # Show scores
        print(f"Scores => You: {user_score} | Computer: {computer_score}\n")

        # Ask to play again
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("\nFinal Scores:")
            print(f"You: {user_score} | Computer: {computer_score}")
            print("Thanks for playing! Goodbye 👋")
            break


# Run the game
play_game()

