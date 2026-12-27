arr = [4, 8, 5, 2, 25]
res = []

for i in range(len(arr)):
    ch = arr[i]
    maxi = -1  # Reset for each element
    for j in range(i + 1, len(arr)):
        if arr[j] < ch:
            maxi = arr[j]
            break
    res.append(maxi)

print(res)
