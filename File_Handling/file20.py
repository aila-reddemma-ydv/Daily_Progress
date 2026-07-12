import string
let=string.ascii_uppercase
n=int(input())
with open("experiment.txt","w") as f:
    for ch in range(0,len(let),n):
        f.write(let[ch:ch+n]+"\n")
print("updated successfully")

