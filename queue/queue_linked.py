class Node:

    def __init__(self,data):
        self.data=data
        self.next=None

class Queue:

    def __init__(self):
        self.front=None
        self.rear=None

    def is_empty(self):
        return self.front is None 

    def enque(self,data):
        new_node=Node(data)
        if self.rear is None:
            self.front=self.rear=new_node
            return

        self.rear.next=new_node
        self.rear=new_node
    
    def deque(self):
        if self.front is None:
            return "underflow"

        value=self.front.data
        self.front=self.front.next

        if self.front is None:
            self.rear=None

        return value

    def peek(self):
        if(self.is_empty()):
            return None

        return self.front.data

    def display(self):
        while self.front is not None:
            print(self.front.data,end="->")
            self.front=self.front.next
        print("None\n")

q=Queue()
q.enque(10)
q.enque(20)
q.enque(30)
print(q.peek())
q.display()
    
