arr = [1, 3, 3, 3, 7, 9]
target = 3

# 1. Find the FIRST occurrence
first = -1
left = 0
right = len(arr) - 1

while left <= right:
    mid = (left + right) // 2
    
    if arr[mid] == target:
        first = mid       # Save this index
        right = mid - 1   # Keep searching to the LEFT for an earlier match
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1

# 2. Find the LAST occurrence
last = -1
left = 0
right = len(arr) - 1

while left <= right:
    mid = (left + right) // 2
    
    if arr[mid] == target:
        last = mid        # Save this index
        left = mid + 1    # Keep searching to the RIGHT for a later match
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1

print([first, last])  # Output: [1, 3]
