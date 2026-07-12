from collections import deque

queue=deque()
q1=deque([1,2])
print(q1)
q1.append(3)#insert at right of dequeue
print(q1)


q1.appendleft(10)#insert at left of deque
print(q1)


q1.extend([10,20])#insert multiple values at end of the dequeue
print(q1)

q1.extendleft([50,50])#insert at left of deque
print(q1)

q1.rotate(1)#rotate the deque how many time uh want
print(q1)

q1.rotate(-1)#rotate left give negative values
print(q1)
queue.append(10)
queue.append(20)
queue.append(30)#inserting 

print(queue.popleft())#removing first elemnt from queue
print(queue[0])#front allow O(1)
print(q1[-1])#rear follow O(1)

q = deque(maxlen=3)

q.append(10)
q.append(20)
q.append(30)

print(q)