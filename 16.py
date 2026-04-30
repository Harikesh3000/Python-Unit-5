import random

for i in range(3):
    row = []
    for j in range(3):
        row.append(random.randint(1, 10))
    print(row)