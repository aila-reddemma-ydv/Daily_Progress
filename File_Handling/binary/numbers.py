import pickle

data = [10, 20, 30, 40]

with open("numbers.dat", "wb") as f:
    pickle.dump(data, f)

print("Binary file created")
with open("numbers.dat","rb") as f:
    data=pickle.load(f)
print(data)