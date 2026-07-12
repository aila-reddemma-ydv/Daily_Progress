upper = lower = digit = 0

with open("text.txt", "r") as f:
    data = f.read()

for ch in data:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digit += 1

print("Upper:", upper)
print("Lower:", lower)
print("Digits:", digit)