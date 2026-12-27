arr = [4, 5, 2, 10, 8]
res = []

for i in range(len(arr)):
    ch = arr[i]
    maxi = -1  # Reset for every element
    for j in range(i + 1, len(arr)):
        if arr[j] > ch:
            maxi = arr[j]
            break
    res.append(maxi)

print(res)
