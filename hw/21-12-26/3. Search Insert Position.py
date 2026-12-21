arr = [1, 3, 6, 9]
target = 5
low=0
high=len(arr)-1
while low<=high:
    mid=(low+high)//2
    if arr[mid]==target:
        print(mid)
        break
    elif target>arr[mid]:
        low=mid+1
    else:
        high=mid-1
print(low)

'''
2
'''
