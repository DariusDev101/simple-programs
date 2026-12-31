import time

print("\033[1m ⌚ Countdown Timer⌚ \033[0m")
print("Enter seconds:")
clock = int(input("> "))
while clock > 0:
    print(clock)
    time.sleep(1)
    clock = clock - 1

print("Time's up!⏲️")
