from random import randint
import sys

start = int(sys.argv[1])
end = int(sys.argv[2])

guessing_num = randint(start, end)


while True:
    try:
        guessed = int(input(f"Guess the number from {start} and {end}: "))
        if guessed < start or guessed > end:
            print(f"Please Enter the number between {start} and {end}")

        if guessed == guessing_num:
            print("Correct!!")
            print("Game Over!")
            break

        else:
            print("Try again")
    except ValueError as e:
        print("Please enter ONLY numbers")
