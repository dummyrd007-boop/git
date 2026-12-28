from collections import deque

readings = [1, 10, 3, 5]
k = 3
queue = deque()
total = 0
result = []

for temp in readings:
    queue.append(temp)
    total += temp
    
    if len(queue) > k:
        oldest = queue.popleft()
        total -= oldest
        
    avg = round(total / len(queue), 2)
    result.append(avg)

print(result)
