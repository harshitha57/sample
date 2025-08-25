class Stack:
    def __init__(self):
        self.stack=[]
    def push(self,data):
        self.stack.append(data)
        pass
    def pop(self):
        self.stack.pop()
        pass
    def peek(self):
        print(self.stack[-1])
        pass
    def isEmpty(self):
        print(len(self.stack)==0)
        pass
    def display(self):
        print(self.stack)
        pass

ob=Stack()
ob.push(10)
ob.push(20)
ob.display()
ob.pop()
ob.isEmpty()
ob.peek()
