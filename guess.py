import random # Lets the computer pick a random number

# Computer picks a number secretly
number = random.randint(1, 10)

# User enters a single guess
guess = int(input("Guess a number between 1 and 10: "))

# Check if the guess is correct
if guess == number:
print("Correct!")
else:
print("Wrong!")