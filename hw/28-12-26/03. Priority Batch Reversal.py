from collections import deque

queue = deque([1, 2, 3, 4, 5])
k = 3
stack = []

for i in range(k):
    stack.append(queue.popleft())

while stack:
    queue.append(stack.pop())

remaining = len(queue) - k
for j in range(remaining):
    queue.append(queue.popleft())

result = list(queue)
print(result)
