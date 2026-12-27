temps = [73, 74, 75, 71, 69, 72, 76, 73]
res = [0] * len(temps)
stack = []  # Stores indices of days waiting for a warmer temp

for i in range(len(temps)):
    while stack and temps[i] > temps[stack[-1]]:
        prev_day = stack.pop()
        res[prev_day] = i - prev_day
    stack.append(i)

print(res)  # [1, 1, 4, 2, 1, 1, 0, 0]
