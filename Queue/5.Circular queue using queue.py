class Circularqueue:
    def __init__(self,size):
        self.size=size
        self.front=0
        self.rear=-1
        self.queue=[None]*self.size
        self.count=0
    def enqueue(self,data):
        if self.count==self.size:
            print("queue overflow....")
            return 
        self.rear=(self.rear+1)%self.size
        self.queue[self.rear]=data
        self.count+=1
    def dequeue(self):
        if self.queue==0:
            if self.queue ==0:
                return "queue underflow"
            data=self.queue[self.front]
            self.queue[self.front]=None
            self.front=(self.front+1)%self.size
            self.count-=1
            return data
    def display(self):
        for i in range (self.count):
            index=(self.front+i)%self.size
            print(self.queue[index],end=" ")
            print()
q=Circularqueue(3)
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()
print("element deleted : ",q.dequeue())
q.display()
q.enqueue(55)
q.display()
print("internal array : ",q.queue)

'''
10 
20 
30 
element deleted :  None
10 
20 
30 
queue overflow....
10 
20 
30 
internal array :  [10, 20, 30]
'''
