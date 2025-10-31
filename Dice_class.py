import random

class DiceSimulator:
    def __init__(self, sides=6):
        self.sides = sides
    def roll(self):
        return random.randint(1,self.sides)
        
    def roll_multiple(self):
        amount = 0
        for i in range(0,2):
            roll = self.roll()
            amount = roll + amount
        return amount