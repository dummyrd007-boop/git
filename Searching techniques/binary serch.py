arr=[1,3,5,6,7,11,5]
target=11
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
