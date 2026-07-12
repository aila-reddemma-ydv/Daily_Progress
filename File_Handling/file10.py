text = input("Enter text to append: ")

with open("text.txt", "a") as f:
    f.write("\n" + text)

with open("text.txt", "r") as f:
    print(f.read())