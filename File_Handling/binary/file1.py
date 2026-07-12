import pickle


l=[
    {"roll":1,"name":"A","marks":90},
    {"roll":2,"name":"B","marks":85},
    {"roll":3,"name":"C","marks":95}
]
with open("set.dat","wb") as f:
    pickle.dump(l,f)
with open("set.dat","rb") as f:
    data=pickle.load(f)
print(data)
l=float("-inf")
for i in data:
    print(i['name'])
    if(i['marks']>l):
        l=i['marks']
print(l)
