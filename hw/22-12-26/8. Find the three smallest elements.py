arr = [19, 4, 12, 4, 8, 2]

for i in range(3):
    minidx = i
    for j in range(i + 1, len(arr)):
        if arr[j] < arr[minidx]:
            minidx = j
    arr[i], arr[minidx] = arr[minidx], arr[i]

print(arr[:3])
