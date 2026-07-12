n = int(input("Enter n: "))

with open("text.txt", "r") as f:
    print("First N chars:", f.read(n))

with open("text.txt", "r") as f:
    print("First Line:", f.readline())

line_no = int(input("Enter line number: "))

with open("text.txt", "r") as f:
    lines = f.readlines()

print("Specific Line:", lines[line_no - 1])