print("\033[1m🌍 Geography Quizz \033[0m")
Score = 0

print("1. What is the capital of France?")
Response = input("> ")
if Response.lower() == "paris":
    print("Correct!")
    Score = Score + 1
else:
    print("The response is wrong!")
    print("The correct response is: Paris")

print("2. What is the capital of Japan?")
Response = input("> ")
if Response.lower() == "tokyo":
    print("Correct!")
    Score = Score + 1
else:
    print("The response is wrong!")
    print("The correct response is: Tokyo")

print("3. What is the largest country by land mass?")
Response = input("> ")
if Response.lower() == "russia":
    print("Correct!")
    Score = Score + 1
else:
    print("The response is wrong!")
    print("The correct response is: Russia")

print("4. What is the smallest country by land mass?")
Response = input("> ")
if Response.lower() == "vatican city":
    print("Correct!")
    Score = Score + 1
else:
    print("The response is wrong!")
    print("The correct response is: Vatican City")

print("5. What is the country with the biggest population?")
Response = input("> ")
if Response.lower() == "india":
    print("Correct!")
    Score = Score + 1
else:
    print("The response is wrong!")
    print("The correct response is: India")

print(f"Score: {Score}/5")
