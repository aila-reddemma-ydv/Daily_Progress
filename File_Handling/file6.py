with open("text.txt", "r") as f1, open("write.txt", "r") as f2:
    data1 = f1.read()
    data2 = f2.read()

with open("merge.txt", "w") as f3:
    f3.write(data1 + "\n" + data2)

print("Merged Successfully")