word = input("Enter word: ")

with open("merge.txt", "r") as f:
    data = f.read()

count = data.split().count(word)

print("Occurrences:", count)