
with open("text.txt", "r") as f:
    data = f.read()

data = data.title()

print(data)