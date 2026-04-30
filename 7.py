import random

count = [0] * 6

for i in range(100):
    num = random.randint(1, 6)
    count[num - 1] += 1

print(count)