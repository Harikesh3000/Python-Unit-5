import random

heads = 0
tails = 0

for i in range(100):
    if random.choice(["H", "T"]) == "H":
        heads += 1
    else:
        tails += 1

print("Heads:", heads)
print("Tails:", tails)