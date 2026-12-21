arr = [7, 4, 5, 2, 1]
k = 2
for i in range(k):
    j = i + 1
    while j > 0 and arr[j] < arr[j-1]:
        arr[j], arr[j-1] = arr[j-1], arr[j]
        j -= 1

print(arr)

'''
[4, 5, 7, 2, 1]
'''
