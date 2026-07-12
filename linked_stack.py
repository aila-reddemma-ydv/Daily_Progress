'''Stack via Linked List
Interviewers ask this.
Why linked list?
Dynamic size.
Node:
Push inserts at head.
Pop removes head.
Still O(1).'''
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
    def push(self,data):#0(1),no traversal
        new_node=Node(data)
        new_node.next=self.top
        self.top=new_node
    def pop(self):#return top element of stack
        if self.top is None:
            return "stack underflow"
        popped=self.top.data
        self.top=self.top.next
        return popped
    def peek():
        if self.top is None:
            return None
        return self.top.data
    def is_empty(self):
        return self.top is None
    def display(self):#O(n)
        temp=self.top
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print("None")
s=Stack()
s.push(10)
s.push(20)
s.push(30)
s.display()
