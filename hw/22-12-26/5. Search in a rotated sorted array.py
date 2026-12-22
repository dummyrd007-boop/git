arr = [15, 18, 2, 4, 8, 12]
target = 4

left = 0
right = len(arr) - 1
ans = -1

while left <= right:
    mid = (left + right) // 2
    
    if arr[mid] == target:
        ans = mid
        break
        
    if arr[left] <= arr[mid]:
        if arr[left] <= target < arr[mid]:
            right = mid - 1
        else:
            left = mid + 1
    else:
        if arr[mid] < target <= arr[right]:
            left = mid + 1
        else:
            right = mid - 1

print(ans)
