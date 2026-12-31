print("\033[1m🔢 Even Or Odd🔢 \033[0m")
print("Enter a number")
number = int(input("> "))

if number % 2 == 0:
    print(f"The number {number} is Even")
else:
    print(f"The number {number} is Odd")
