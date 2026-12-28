from collections import deque

stream = "aabc"
freq = {}
queue = deque()
result = []

for ch in stream:
    freq[ch] = freq.get(ch, 0) + 1
    queue.append(ch)
    
    while queue and freq[queue[0]] > 1:
        queue.popleft()
        
    if queue:
        result.append(queue[0])
    else:
        result.append("#")

output = "".join(result)
print(output)
