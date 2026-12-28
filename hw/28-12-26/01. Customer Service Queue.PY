from collections import deque

operations = ["ADD 10", "ADD 20", "ADD 30", "SERVE"]
queue = deque()

for op in operations:
    parts = op.split()
    if parts[0] == "ADD":
        customer = int(parts[1])
        queue.append(customer)
    elif parts[0] == "SERVE":
        queue.popleft()

result = list(queue)
print(result)
