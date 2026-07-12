n = int(input("Enter n: "))

with open("text.txt", "r") as f:
    lines = f.readlines()

for line in lines[-n:]:
    print(line)