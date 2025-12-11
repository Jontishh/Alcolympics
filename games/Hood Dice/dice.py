import random

class Dice:
    def __init__(self, sides=6):
        self.sides = sides

    def roll(self):
        """Roll the dice and return a random value between 1 and number of sides."""
        return random.randint(1, self.sides)
