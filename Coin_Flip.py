import random
import time

print("\033[1m🪙  Coin Flip🪙 \033[0m")
picks = ("Head", "Tail")
print("Flipping...")

time.sleep(1)

coin = random.choice(picks)
print(coin)
