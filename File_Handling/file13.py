with open("text.txt", "r") as f:
    words = f.read().split()

freq = {}

for word in words:
    freq[word] = freq.get(word, 0) + 1

for k, v in freq.items():
    print(k, ":", v)