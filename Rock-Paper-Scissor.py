import random

def get_computer_choice():
    options = ["rock", "paper", "scissors"]
    return random.choice(options)

def determine_winner(user, computer):
    if user == computer:
        return "tie"
    if (user == "rock" and computer == "scissors") or \
       (user == "scissors" and computer == "paper") or \
       (user == "paper" and computer == "rock"):
        return "user"
    else:
        return "computer"

def play_game():
    user_score = 0
    computer_score = 0
    print("--- Rock, Paper, Scissors ---")
    print("Rules: Rock beats Scissors | Scissors beat Paper | Paper beats Rock")
    while True:
        print(f"\nScore -> You: {user_score} | Computer: {computer_score}")
        user_choice = input("Enter Rock, Paper, or Scissors (or 'q' to quit): ").lower().strip()
        if user_choice == 'q':
            print("\nFinal Result:")
            print(f"You: {user_score} | Computer: {computer_score}")
            print("Thanks for playing! Goodbye.")
            break
        if user_choice not in ["rock", "paper", "scissors"]:
            print("Invalid choice! Please try again.")
            continue
        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")
        result = determine_winner(user_choice, computer_choice)
        if result == "tie":
            print(f"Both chose {user_choice}. It's a tie!")
        elif result == "user":
            print(f"Victory! {user_choice.capitalize()} beats {computer_choice}.")
            user_score += 1
        else:
            print(f"Defeat! {computer_choice.capitalize()} beats {user_choice}.")
            computer_score += 1

if __name__ == "__main__":
    play_game()