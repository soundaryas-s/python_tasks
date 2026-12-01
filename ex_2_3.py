# 1. pick a random number between 1 and 20
from random import randint
number = randint(1, 20)
attempts = 0
# 2. loop forever
while True:
    attempts += 1
    # 3.   ask for a guess and convert it to int
    guess = int(input("Enter your guess: "))
# 4.   if too low, print "higher"; if too high, print "lower"
    if guess < number:
        print("higher")
    elif guess > number:
        print("lower")
# 5.   if correct, print "Correct!" and stop
    else:
        print(f"Correct! You took {attempts} attempts")
        break