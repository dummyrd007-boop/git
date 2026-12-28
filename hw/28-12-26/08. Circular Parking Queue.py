capacity = 3
operations = ["ADD 10", "ADD 20", "ADD 30", "REMOVE", "ADD 40"]

queue = [None] * capacity
front = 0
rear = 0
size = 0

for op in operations:
    parts = op.split()
    if parts[0] == "ADD":
        if size < capacity:
            vehicle = int(parts[1])
            queue[rear] = vehicle
            rear = (rear + 1) % capacity
            size += 1
    elif parts[0] == "REMOVE":
        if size > 0:
            queue[front] = None
            front = (front + 1) % capacity
            size -= 1

result = []
for i in range(size):
    index = (front + i) % capacity
    result.append(queue[index])

print(result)
