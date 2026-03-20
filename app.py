import random

print("Welcome to the Number Guessing Game!")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Enter a number between 1 and 100: "))

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print("Correct! You guessed the number! YAYYYYYYYY!!!!!!!")
            print(f"You guessed it in {attempts} tries.")
            break

    except ValueError:
        print("Invalid input! Please enter a whole number.")