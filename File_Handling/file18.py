chars = []

with open("text.txt", "r") as f:
    data = f.read()

for ch in data:
    if ch not in [" ","\n"]:
        chars.append(ch)

print(chars)