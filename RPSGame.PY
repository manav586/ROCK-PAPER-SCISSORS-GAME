import random

# Function: Get computer's random choice
def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

# Function: Validate user input
def get_user_choice():
    while True:
        choice = input("Enter Rock, Paper, or Scissors: ").strip().lower()
        if choice in ["rock", "paper", "scissors"]:
            return choice
        else:
            print("❌ Invalid input! Please type Rock, Paper, or Scissors.\n")

# Function: Determine winner
def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

# Function: Main game loop
def play_game():
    user_score = 0
    computer_score = 0

    print("🎮 Welcome to Rock, Paper, Scissors!\n")
    
    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()

        print(f"\n🧑 You chose: {user_choice.capitalize()}")
        print(f"💻 Computer chose: {computer_choice.capitalize()}")

        result = determine_winner(user_choice, computer_choice)
        print("➡️ Result:", result)

        # Update scores
        if "You win" in result:
            user_score += 1
        elif "Computer wins" in result:
            computer_score += 1

        print(f"📊 Score -> You: {user_score} | Computer: {computer_score}\n")

        # Replay option
        again = input("Do you want to play again? (yes/no): ").strip().lower()
        if again != "yes":
            print("\n👋 Thanks for playing!")
            print(f"🏁 Final Score -> You: {user_score} | Computer: {computer_score}")
            break

# Run the game
if __name__ == "__main__":
    play_game()
