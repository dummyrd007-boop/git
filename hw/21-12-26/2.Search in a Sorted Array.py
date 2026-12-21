arr = [2, 5, 8, 12, 19]
target = 12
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

  '''
  3
  '''
