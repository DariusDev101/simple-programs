print("\033[1m ✖️  Multiplication_Table_Generator✖️ \033[0m")
print("Enter a number:")
number = int(input("> "))

for i in range(0, 11):
    result = number * i
    print(f"{number} * {i} = {result}")
