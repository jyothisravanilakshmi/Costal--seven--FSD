
import random

while True:
    target = random.randint(1, 100)
    attempt = 0

    print("Guess a number between 1 and 100")

    while True:
        guess = int(input("Enter your guess: "))
        attempt += 1

        if guess == target:
            print("Congratulations! You guessed the number in", attempt, "attempts")
            break

        elif abs(guess - target) <= 5:
            print("HOT!! You are very close!🔥")

        elif abs(guess - target) <= 15:
            print("WARM!! You are getting near!")

        else:
            print("COLD!! You are far away!")

    replay = input("Do you want to play again? yes/no: ")

    if replay.lower() != "yes":
        print("Thank you for playing!")
        break
