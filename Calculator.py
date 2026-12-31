print("Calculator made in Python")
first_number = int(input("first_number: "))
operation = input("operation(+, -, *, /.): ")
second_number = int(input("second_number: "))
if operation == "+":
    result = first_number + second_number
elif operation == "-":
    result = first_number - second_number
elif operation == "*":
    result = first_number * second_number
elif operation == "/":
    result = first_number / second_number
else:
    result = "Invalid operation"

print(f"Result: {result}")
