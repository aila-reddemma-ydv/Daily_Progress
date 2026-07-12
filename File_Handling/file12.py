with open("text.txt", "r") as f:
    words = f.read().split()

l=""
for i in words:
    if len(l)<len(i):
        l=""
        l+=i

print("Longest Word:", l)