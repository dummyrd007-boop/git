import heapq
queue=[]
heapq.heappush(queue,5)
heapq.heappush(queue,1)
heapq.heappush(queue,-8)
heapq.heappush(queue,3)

print(queue) #[-8, 3, 1, 5]

print(heapq.heappop(queue))
print(heapq.heappop(queue))
print(heapq.heappop(queue))
print(heapq.heappop(queue))

newq=[]
heapq.heappush(newq,("send email",3))
heapq.heappush(newq,("first resolve the issue",1))
heapq.heappush(newq,("generate report",2))

print(newq)
print(heapq.heappop(newq))
print(heapq.heappop(newq))
print(heapq.heappop(newq))

'''
[-8, 3, 1, 5]
-8
1
3
5
[('first resolve the issue', 1), ('send email', 3), ('generate report', 2)]
('first resolve the issue', 1)
('generate report', 2)
('send email', 3)
'''
