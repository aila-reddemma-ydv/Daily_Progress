text = input("Enter text: ")

with open("write.txt", "w") as f:
    f.write(text)

print("Data written successfully")