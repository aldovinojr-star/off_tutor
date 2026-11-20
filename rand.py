import random

number_to_guess = random.randint(1, 100)

while True:
    try:
        user_input = input("Guess the Number between 1 - 100: ")
        guess = int(user_input)

        if guess < number_to_guess:
            print("Guess too low")

        elif guess > number_to_guess:
            print("Guess too high")
                
        else:
            print("That's correct")
            break

    except ValueError:
        print("Please enter a valid Number")
