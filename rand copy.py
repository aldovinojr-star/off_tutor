import random

options = ("rock", "paper", "scissors")
player = None
computer = random.choice(options)

player = input("Enter rock, paper or scissors: ")
print(f"Player: {player}")
print(f"Computer: {computer}")