queue=[]
queue.append(10)
queue.append(20)
queue.append(30)
print(queue)  # [10, 20, 30]
queue.pop(0)
print(queue) # [20, 30]
queue.append(44)
print(queue)
print("Peek element: ",queue[0])
print("Rear element: ",queue[-1])

# Peek element:  20
# Rear element:  44

if len(queue)==0:
    print("queue is empty")
else:
    print("has elements ")

# has elements 

capacity=3
q=[10,20,30]
if len(q)==capacity:
    print("queue overflow")
else:
    q.append(40)

# queue overflow

newq=[]
if len(newq)==0:
    print("queue underflow")

else:
    newq.pop(0)

# queue underflow
