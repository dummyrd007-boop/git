arr = [2, 5, 9, 14]
target = 8

left = 0
right = len(arr) - 1
ans = -1

while left <= right:
    mid = (left + right) // 2
    
    if arr[mid] == target:
        ans = mid
        break
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1

# If target wasn't found, 'left' points to the exact insert index
if ans == -1:
    ans = left

print(ans)  # Output: 2
