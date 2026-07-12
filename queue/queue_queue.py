from queue import Queue

q=Queue()

q.put(10)#inserting lemnets
q.put(20)

print(q.get())#getting fisrt elemnts
print(q.get())
print(q.qsize())

