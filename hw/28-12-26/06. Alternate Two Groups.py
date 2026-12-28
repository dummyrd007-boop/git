from collections import deque

queue = deque([1, 2, 3, 4, 5, 6])
half = len(queue) // 2
firstHalf = deque()

for i in range(half):
    firstHalf.append(queue.popleft())

while firstHalf:
    queue.append(firstHalf.popleft())
    queue.append(queue.popleft())

result = list(queue)
print(result)
