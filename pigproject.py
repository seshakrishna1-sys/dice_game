

import random
import time

# Optional: seed with current time to avoid deterministic sequences in some environments
random.seed(time.time())

def roll():
    """Return a random die value from 1 to 6."""
    return random.randint(1, 6)

def get_num_players():
    """Ask user for number of players (2-4). Returns an int."""
    while True:
        raw = input("Enter the number of players (2-4): ").strip()
        # Accept only digits (no + or -). Strip removes stray spaces.
        if raw.isdigit():
            n = int(raw)
            if 2 <= n <= 4:
                return n
            print("Must be between 2 and 4 players. Try again.")
        else:
            print("Invalid input. Please enter a number like 2, 3, or 4.")

def print_scores(scores):
    """Prints a simple scoreboard."""
    print("\n=== Scores ===")
    for i, s in enumerate(scores, start=1):
        print(f"Player {i}: {s}")
    print("==============\n")

def play_game():
    max_score = 50
    players = get_num_players()
    player_scores = [0] * players

    print("\nGame start! First to reach", max_score, "wins.")
    print_scores(player_scores)

    game_over = False
    while not game_over:
        for idx in range(players):
            print(f"\n--- Player {idx + 1}'s turn ---")
            print("Total score:", player_scores[idx])
            current_turn_score = 0

            while True:
                choice = input("Roll? (type 'y' to roll, any other key to hold): ").strip().lower()
                if choice != "y":
                    # Player chose to hold
                    print("You chose to hold.")
                    break

                # Roll the die
                v = roll()
                print("You rolled:", v)

                if v == 1:
                    # Turn ends with zero points gained
                    current_turn_score = 0
                    print("Rolled a 1! Turn over, no points added this turn.")
                    break
                else:
                    current_turn_score += v
                    print("Current turn score:", current_turn_score)
                    # continue asking to roll or hold

            # Add this turn's points to player's total
            player_scores[idx] += current_turn_score
            print("Total score for Player", idx + 1, "is now:", player_scores[idx])

            # Check for winner
            if player_scores[idx] >= max_score:
                game_over = True
                break

        # Show scoreboard after each round
        print_scores(player_scores)

    # Determine winners (handles ties)
    highest = max(player_scores)
    winners = [i + 1 for i, s in enumerate(player_scores) if s == highest]
    if len(winners) == 1:
        print(f"🎉 Player {winners[0]} wins with {highest} points! 🎉")
    else:
        print(f"🎉 It's a tie between players {', '.join(map(str, winners))} with {highest} points! 🎉")

if __name__ == "__main__":
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing! Goodbye.")
            break
        print("\nStarting a new game...\n")
