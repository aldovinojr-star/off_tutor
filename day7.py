import random
playing = True
while playing:
    choice = input("Would you like to play? (y/n): ")
    if choice.lower() == "y":
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        print(f"({die1},{die2})")
    elif choice.lower() == "n":
        print("Thanks for playing!")
        break
    else:
        print("Wrong Input")