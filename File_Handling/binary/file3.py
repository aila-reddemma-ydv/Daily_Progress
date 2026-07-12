with open('without_pickle.dat','wb') as f:
    f.write(b"hello")
with open("without_pickle.dat",'rb') as f:
    data=f.read()
print(data)

