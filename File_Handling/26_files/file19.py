import string

#for letter in string.ascii_uppercase:
for i in range(65,91):
    with open(chr(i) + ".txt", "w") as f:
        f.write(chr(i))

print("26 files created")