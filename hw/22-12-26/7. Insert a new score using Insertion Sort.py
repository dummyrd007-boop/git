arr = [12, 25, 40, 55]
new_score = 30

pos = len(arr)
for i in range(len(arr)):
    if arr[i] > new_score:
        pos = i
        break

arr.insert(pos, new_score)
print(arr)
