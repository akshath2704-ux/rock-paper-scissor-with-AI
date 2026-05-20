import random

CHOICES = ["rock", "paper", "scissors"]
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

class SimpleAI:
    def __init__(self):
        self.player_history = []

    def get_move(self):
        if len(self.player_history) < 3:
            return random.choice(CHOICES)
        freq = {c: self.player_history.count(c) for c in CHOICES}
        most_freq = max(freq, key=freq.get)
        if freq[most_freq] / len(self.player_history) > 0.4:
            counter = [k for k, v in BEATS.items() if v == most_freq][0]
            return counter if random.random() < 0.7 else random.choice(CHOICES)
        last_player = self.player_history[-1]
        predicted = random.choice([c for c in CHOICES if c!= last_player])
        counter = [k for k, v in BEATS.items() if v == predicted][0]

        return counter

    def update(self, player_move):
        self.player_history.append(player_move)

def play_game():
    ai = SimpleAI()
    wins, losses, ties = 0, 0, 0

    print("Rock Paper Scissors vs AI")
    print("Type 'rock', 'paper', 'scissors', or 'quit'\n")

    while True:
        player = input("Your move: ").lower().strip()
        if player == "quit":
            break
        if player not in CHOICES:
            print("Invalid move. Try again.")
            continue

        ai_move = ai.get_move()
        print(f"AI played: {ai_move}")

        if player == ai_move:
            print("Tie!")
            ties += 1
        elif BEATS[player] == ai_move:
            print("You win!")
            wins += 1
        else:
            print("AI wins!")
            losses += 1

        ai.update(player)
        print(f"Score: You {wins} - {losses} AI - Ties {ties}\n")

    print(f"\nFinal Score: {wins}W {losses}L {ties}T")
    print("Thanks for playing!")

if __name__ == "__main__":
    play_game()