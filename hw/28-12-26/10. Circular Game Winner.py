from collections import deque

n = 5
k = 2
queue = deque()

for i in range(1, n + 1):
    queue.append(i)

while len(queue) > 1:
    for i in range(k - 1):
        queue.append(queue.popleft())
    queue.popleft()

winner = queue[0]
print(winner)
