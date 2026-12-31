import random

print("\033[1m 🪨  Rock, 📃 Paper, ✂️  Scissors \033[0m")
print("Pick one!")
picks = ["rock", "paper", "scissors"]
npc = random.choice(picks)

pick = input("> ")
print(f"NPC: {npc}")

if pick == npc:
    print("Draw!")
elif pick == "rock" and npc == "paper":
    print("You lost!")
elif pick == "rock" and npc == "scissors":
    print("You won!")
elif pick == "paper" and npc == "rock":
    print("You won!")
elif pick == "paper" and npc == "scissors":
    print("You lost!")
elif pick == "scissors" and npc == "rock":
    print("You lost!")
elif pick == "scissors" and npc == "paper":
    print("You won!")
elif pick != "rock" and pick != "paper" and pick != "scissors":
    print("Invalid choice!")
