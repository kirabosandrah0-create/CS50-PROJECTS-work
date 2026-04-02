import random  # Lets the computer pick a random number



number = random.randint(1, 10)  # Computer picks a number secretly



while True:  # Keep asking the user until they guess correctly

    guess = int(input("Guess a number between 1 and 10: "))  # User enters a guess



    if guess == number:  # If user guessed correctly

        print("Correct!")

        break  # Stop the game

    elif guess < number:  # If the guess is too low

        print("Too low")

    else:  # If the guess is too high

        print("Too high")