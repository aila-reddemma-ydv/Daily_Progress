line1 = input("Line1: ")
line2 = input("Line2: ")
line3 = input("Line3: ")

with open("write.txt", "r") as f:
    old = f.read()

with open("write.txt", "w") as f:
    f.write(line1 + "\n")
    f.write(line2 + "\n")
    f.write(line3 + "\n")
    f.write(old)