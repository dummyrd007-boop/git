def quicksort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]
    left = []
    middle = []
    right = []

    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)

    return quicksort(left) + middle + quicksort(right)

arr = [14, 6, 9, 2, 18, 5, 11]
sortedarr = quicksort(arr)
median = sortedarr[len(sortedarr) // 2]
print(median)
