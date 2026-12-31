import random
import time

print("\033[1m🎲 Dice Roller🎲\033[0m")
print("Rolling...")
time.sleep(1)

dice = random.randint(1, 6)
print(f"You rolled: {dice}")
