import random

print("\033[1m 🔢 Number Guesser \033[0m")
print("Pick a number between 1-100")
number = random.randint(1, 100)
tries = 0

while True:
    control = int(input("> "))
    if control > number:
        print("Too big")
        tries = tries + 1
    elif control < number:
        print("Too small")
        tries = tries + 1

    if control == number:
        print(f"✨ You guessed, the number is {number}✨")
        print(f"⏱️  You guessed in {tries} tries!⏱️")
        break
