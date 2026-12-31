print("\033[1m🎂 Age Calculator🎂\033[0m")

print("Enter your birth year:")
birth_year = int(input("> "))

print()

print("Enter the current year:")
current_year = int(input("> "))

print()

age = current_year - birth_year
print(f"You are {age} years old!")
