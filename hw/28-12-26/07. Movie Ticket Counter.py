from collections import deque

tickets = [2, 3, 2]
k = 2
queue = deque()

for i in range(len(tickets)):
    queue.append((i, tickets[i]))

time = 0

while queue:
    person, remaining = queue.popleft()
    time += 1
    remaining -= 1
    
    if remaining == 0:
        if person == k:
            break
    else:
        queue.append((person, remaining))

print(time)
