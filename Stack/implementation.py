class Stack:
    def __init__(self):
        self.stack=[]
    def push(self,val):
        self.stack.append(val)
    def pop(self):
        self.stack.pop()
    def peek(self):
        return self.stack[-1]
    def isempty(self):
        return len(self.stack)==0

    def search(self,ele):
        if ele in self.stack:
            print("element found")

        else:
            print("element not found")

    def deleteall(self):
        self.stack.clear()

    def size(self):
        return len(self.stack)

    def display(self):
        return self.stack


obj=Stack()
obj.push(10)
obj.push(20)
obj.push(30)
print(obj.display())



'''
[10, 20, 30]
'''
