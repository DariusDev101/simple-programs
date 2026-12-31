print("\033[1m🌡️  Temperature Converter🌡️\033[0m")
print("Celsius (°C) to Fahrenheit (°F)")
print("Enter temperature in Celsius:")

Celsius = float(input("> "))

Feh = (Celsius * 9/5) + 32

print(f"{Celsius}°C = {Feh}°F")
