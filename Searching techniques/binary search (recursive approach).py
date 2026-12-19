arr=[1,3,5,6,7,11,5]
target=11
low=0
high=len(arr)-1
def bs(arr,target,low,high):
    mid=(low+high)//2
    if low>high:
        return -1
    if target==arr[mid]:
        return mid
    elif target>arr[mid]:
        return bs(arr,target,mid+1,high)
    else:
        return  bs(arr,target,low,mid-1)

res=bs(arr,target,low,high)
print(res)
