with open("merge.txt", "r") as f1:
    data = f1.read()

with open("destination.txt", "w") as f2:
    f2.write(data)

print("File copied successfully")