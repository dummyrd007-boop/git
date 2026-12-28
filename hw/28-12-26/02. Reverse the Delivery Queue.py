from collections import deque

queue = deque([10, 20, 30, 40, 50])
stack = []

while queue:
    stack.append(queue.popleft())

while stack:
    queue.append(stack.pop())

result = list(queue)
print(result)
