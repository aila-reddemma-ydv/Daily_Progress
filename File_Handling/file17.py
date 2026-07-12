with open("text.txt", "r") as f:
    data = f.read().split()

#words = data.replace(",", " ").split()

print("Total Words:", len(data))