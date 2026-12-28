class Queue:
    def __init__(self):
        self.queue=[]
    def push(self,val):
        self.queue.append(val)

    def pop(self):
        if  not self.queue:
            print("queue underflow")

        return self.queue.pop(0)

    def front(self):
        if not self.queue:
            print("queue is empty")
        return self.queue[0]

    def rear(self):
        if not self.queue:
            print("queue is empty")
        return self.queue[-1]

    def isEmpty(self):
        if  len(self.queue)==0:
            return "queue is empty"
        else:
            return "having elements"

    def size(self):
        return len(self.queue)

    def display(self):
        return self.queue

obj=Queue()
obj.push(10)
obj.push(22)
obj.push(88)
print(obj.display())
print(obj.pop())
print(obj.front())
print(obj.rear())
print(obj.display())
print(obj.size())
print(obj.isEmpty())

'''
[10, 22, 88]
10
22
88
[22, 88]
2
having elements
'''
