import random

with open("text.txt", "r") as f:
    lines = f.readlines()

print(random.choice(lines).strip())