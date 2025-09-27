import random
import time

def get_user_choice():
    while True:
        choice = input("Enter your choice (rock/paper/scissors): ").lower()
        if choice in ['rock', 'paper', 'scissors']:
            return choice
        print("Invalid choice. Please try again.")

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It's a tie!"
    
    winning_combinations = {
        'rock': 'scissors',
        'scissors': 'paper',
        'paper': 'rock'
    }
    
    if winning_combinations[user_choice] == computer_choice:
        return "You win!"
    return "Computer wins!"

def play_game():
    score = {"user": 0, "computer": 0}
    
    while True:
        print("\n=== Rock Paper Scissors ===")
        print(f"Score - You: {score['user']} Computer: {score['computer']}")
        
        user_choice = get_user_choice()
        print("\nRock...")
        time.sleep(0.5)
        print("Paper...")
        time.sleep(0.5)
        print("Scissors...")
        time.sleep(0.5)
        print("Shoot!\n")
        
        computer_choice = get_computer_choice()
        print(f"Your choice: {user_choice}")
        print(f"Computer's choice: {computer_choice}")
        
        result = determine_winner(user_choice, computer_choice)
        print(f"\n{result}")
        
        if "You win" in result:
            score['user'] += 1
        elif "Computer wins" in result:
            score['computer'] += 1
        
        play_again = input("\nPlay again? (yes/no): ").lower()
        if play_again != 'yes':
            print("\nFinal Score:")
            print(f"You: {score['user']} Computer: {score['computer']}")
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    play_game()