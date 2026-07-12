count = 0

with open("text.txt", "r") as f:
    for line in f:
        count += 1

print("Total Lines:", count)