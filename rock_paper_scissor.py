"""
Rock Paper Scissors Game
A user-friendly command-line game with score tracking and nice UI
"""

import random
import time

# Game choices
CHOICES = {
    'r': 'Rock',
    'p': 'Paper', 
    's': 'Scissors'
}

# Winning combinations
WINNING_COMBOS = {
    'r': 's',  # Rock beats Scissors
    'p': 'r',  # Paper beats Rock
    's': 'p'   # Scissors beats Paper
}

def print_slow(text, delay=0.03):
    """Print text with a typewriter effect"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def display_header():
    """Display game header"""
    print("\n" + "="*50)
    print("       🪨 ROCK PAPER SCISSORS 🖐️✂️")
    print("="*50)
    print()

def display_rules():
    """Display game rules"""
    print("\n📋 GAME RULES:")
    print("-" * 30)
    print("  🪨 Rock     beats ✂️ Scissors")
    print("  📄 Paper    beats 🪨 Rock")
    print("  ✂️ Scissors beats 📄 Paper")
    print("-" * 30)

def get_player_choice():
    """Get and validate player's choice"""
    while True:
        print("\n🎮 YOUR TURN!")
        print("Choose your move:")
        print("  [R] Rock     🪨")
        print("  [P] Paper    📄")
        print("  [S] Scissors ✂️")
        print("  [Q] Quit Game")
        
        choice = input("\n👉 Enter your choice (R/P/S/Q): ").lower().strip()
        
        if choice in ['r', 'p', 's']:
            return choice
        elif choice == 'q':
            return 'q'
        else:
            print("\n❌ Invalid choice! Please enter R, P, S, or Q.")

def get_computer_choice():
    """Generate random computer choice"""
    return random.choice(['r', 'p', 's'])

def determine_winner(player, computer):
    """Determine the winner of the round"""
    if player == computer:
        return 'tie'
    elif WINNING_COMBOS[player] == computer:
        return 'player'
    else:
        return 'computer'

def display_choices(player_choice, computer_choice):
    """Display both choices with animation"""
    print("\n🖐️  Rock...")
    time.sleep(0.5)
    print("🖐️  Paper...")
    time.sleep(0.5)
    print("🖐️  Scissors...")
    time.sleep(0.5)
    
    player_emoji = {'r': '🪨', 'p': '📄', 's': '✂️'}
    computer_emoji = {'r': '🪨', 'p': '📄', 's': '✂️'}
    
    print(f"\n📊 RESULTS:")
    print(f"  You chose:     {player_emoji[player_choice]} {CHOICES[player_choice]}")
    print(f"  Computer chose: {computer_emoji[computer_choice]} {CHOICES[computer_choice]}")

def display_result(winner):
    """Display the round result"""
    if winner == 'player':
        print("\n🎉 YOU WIN THIS ROUND! 🎉")
    elif winner == 'computer':
        print("\n😢 COMPUTER WINS THIS ROUND! 😢")
    else:
        print("\n🤝 IT'S A TIE! 🤝")

def display_score(player_score, computer_score, rounds):
    """Display current score"""
    print(f"\n📈 SCORE BOARD (After {rounds} round(s)):")
    print("-" * 30)
    print(f"  👤 You:     {player_score}")
    print(f"  🤖 Computer: {computer_score}")
    print("-" * 30)

def display_final_result(player_score, computer_score):
    """Display final game result"""
    print("\n" + "="*50)
    print("          🏆 FINAL RESULTS 🏆")
    print("="*50)
    print(f"\n  👤 Your Score:      {player_score}")
    print(f"  🤖 Computer Score:  {computer_score}")
    
    if player_score > computer_score:
        print("\n  🎊 CONGRATULATIONS! YOU WIN THE GAME! 🎊")
    elif player_score < computer_score:
        print("\n  💻 COMPUTER WINS! BETTER LUCK NEXT TIME! 💻")
    else:
        print("\n  🤝 IT'S A TIE GAME! WELL PLAYED! 🤝")
    
    print("\n" + "="*50)

def play_again():
    """Ask if player wants to play again"""
    while True:
        choice = input("\n🔄 Play again? (Y/N): ").lower().strip()
        if choice in ['y', 'yes', 'n', 'no']:
            return choice in ['y', 'yes']
        else:
            print("❌ Please enter Y or N.")

def play_round(player_score, computer_score, round_num):
    """Play a single round"""
    print(f"\n📌 ROUND {round_num}")
    print("-" * 20)
    
    player_choice = get_player_choice()
    
    if player_choice == 'q':
        return 'quit', player_score, computer_score
    
    computer_choice = get_computer_choice()
    
    display_choices(player_choice, computer_choice)
    
    winner = determine_winner(player_choice, computer_choice)
    display_result(winner)
    
    if winner == 'player':
        player_score += 1
    elif winner == 'computer':
        computer_score += 1
    
    display_score(player_score, computer_score, round_num)
    
    return 'continue', player_score, computer_score

def main():
    """Main game function"""
    # Welcome message
    display_header()
    print_slow("👋 Welcome to Rock Paper Scissors!")
    time.sleep(0.5)
    display_rules()
    
    input("\nPress Enter to start playing...")
    
    player_score = 0
    computer_score = 0
    round_num = 1
    
    while True:
        result, player_score, computer_score = play_round(
            player_score, computer_score, round_num
        )
        
        if result == 'quit':
            print("\n👋 Thanks for playing! Goodbye!")
            break
        
        round_num += 1
        
        if not play_again():
            display_final_result(player_score, computer_score)
            print("👋 Thanks for playing! Goodbye!\n")
            break
    
    input("\nPress Enter to exit...")
# main method
if __name__ == "__main__":
    main()

