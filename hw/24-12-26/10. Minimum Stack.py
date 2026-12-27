class Stack:
    def __init__(self):
        
        self.stack=[]
    def push(self,val):
        self.stack.append(val)

    def pop(self):
        self.stack.pop()
    def top(self):
        print(self.stack[-1])
    def  getMin(self):
        print(min(self.stack))

obj=Stack()
obj.push(5)
obj.push(2)
obj.push(3)
obj.getMin()
obj.pop()
obj.top()
obj.pop()
obj.getMin()

