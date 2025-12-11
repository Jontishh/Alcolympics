from dice import Dice
import random

class HoodDiceGame:
    def __init__(self, players):
        self.players = players
        self.klunkar = {player: 0 for player in players}
        self.scores = {player: 0 for player in players}  # Track wins as shooter
        self.dice1 = Dice()
        self.dice2 = Dice()
        self.pot = 0
        self.current_shooter = [players]
        self.current_shooter_index = None  # Track who has the dice
        self.win_count = 0
        self.active_players = 0

    def roll_dice(self):
        return self.dice1.roll() + self.dice2.roll()

    def decide_shooter(self):
        input("\nPress Enter to roll for shooter...")
        rolls = {player: self.dice1.roll() for player in self.players}
        for player, roll in rolls.items():
            print(f"{player} rolled {roll}")
        self.current_shooter = max(rolls, key=rolls.get)
        print(f"Shooter decided: {self.current_shooter} with a roll of {rolls[self.current_shooter]}")
        self.current_shooter_index = self.players.index(self.current_shooter)
        return self.current_shooter

    def betting_phase(self):
        shooter = self.current_shooter
        bet = input(f"\n{shooter}'s turn to bet klunkar: ")

        while not bet.isnumeric() or int(bet) <= 0:
            bet = input("Invalid input. Enter a positive whole number: ")
        
        bet = int(bet)
        self.active_players = 1  # Shooter is always active
        self.pot = bet
        print(f"{shooter} bets {bet} klunkar. Pot is now {self.pot}")

        for player in self.players:
            if player == shooter:
                continue
            action = input(f"{player}, do you want to fade {bet} klunkar or pass? (y/n): ").lower()
            while action not in ['y', 'n']:
                action = input("Invalid input. Please enter 'y' to fade or 'n' to pass: ").lower()
            if action == 'y':
                self.pot += bet
                print(f"{player} fades, adding {bet} klunkar. Pot: {self.pot}")
                self.active_players += 1
            else:
                print(f"{player} passes.")

        # If only shooter is active, they win automatically
        if self.active_players == 1:
            print(f"Only {shooter} is playing. They win the pot of {self.pot} klunkar by default!")
            self.klunkar[shooter] += self.pot
            self.pot = 0
            self.scores[shooter] += 1
            self.win_count += 1
            return True  # Round ended automatically

        return False  # Round continues to come-out roll
                    
        

    def come_out_roll(self):
        shooter = self.current_shooter
        input(f"\n{shooter} rolls the come-out dice. Press Enter...")
        print("Shooter WIN: (7, 11)\nShooter LOSS: (2, 3, 12)\nPoint: (4, 5, 6, 8, 9, 10)")
        roll = self.roll_dice()
        print(f"{shooter} rolls {roll} on the come-out roll.")

        if roll in [7, 11]:
            print(f"{shooter} wins on a Natural!")
            self.klunkar[shooter] += self.pot
            self.pot = 0
            self.scores[shooter] += 1
            self.win_count += 1
            return True
        elif roll in [2, 3, 12]:
            print(f"{shooter} craps out and loses.")
            return False
        else:
            print(f"Point is established at {roll}")
            return self.point_phase(roll)

    def point_phase(self, point):
        shooter = self.current_shooter
        print(f"Shooter WIN: {point}\nShooter LOSS: 7")
        while True:
            input(f"\n{shooter} rolls the dice for point {point}. Press Enter...")
            roll = self.roll_dice()
            print(f"{shooter} rolls {roll}")

            if roll == point:
                print(f"{shooter} hits the point and wins!")
                self.klunkar[shooter] += self.pot
                self.scores[shooter] += 1
                return True
            elif roll == 7:
                print(f"{shooter} rolls a 7 and loses.")
                return False
            
    def change_shooter(self):
        # current_index = self.players.index(self.current_shooter)
        next_index = (self.current_shooter_index + 1) % len(self.players)
        self.current_shooter = self.players[next_index]
        self.current_shooter_index = next_index
        print(f"Dice passes to {self.current_shooter}")

    def play_game(self):
        print("Starting Hood Dice Game!")
        
        while self.win_count < 3:
            self.decide_shooter()  # Decide shooter at start of each round

            while self.win_count < 3:
                round_over = self.betting_phase()
                if round_over:
                    # Shooter won automatically, pass dice to next shooter
                    self.change_shooter()
                    continue

                # Proceed with come-out roll
                won = self.come_out_roll()
                if not won:
                    print(f"{self.current_shooter} lost the round.")
                    self.change_shooter()
                else:
                    print(f"{self.current_shooter} won the round and keeps the dice!")
                    print(f"{self.current_shooter} can give out {self.klunkar} klunkar!")

        print(f"\n3 wins! Game over.")
        print("Final klunkar:", self.klunkar)


# Example usage
if __name__ == "__main__":
    players = ["Alice", "Bob", "Charlie"]
    game = HoodDiceGame(players)
    game.play_game()
    print("\nFinal klunkar:", game.klunkar)
