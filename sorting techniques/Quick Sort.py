def partition(arr,low,high):
    pivot=arr[low]
    i=low+1
    j=high
    while i<=j:
        while i<=high and arr[i]<=pivot:
            i+=1
        while j>low and arr[j]>pivot:
            j-=1
        if i<j:
            swap(arr,i,j)
    swap(arr,low,j)
    return j #partition index

def swap(arr,i,j):
    arr[i],arr[j]=arr[j],arr[i]

def quickSort(arr,low,high):
    if low<high:
        pi=partition(arr,low,high)
        quickSort(arr,low,pi-1)
        quickSort(arr,pi+1,high)

arr=[4,6,2,5,7,9,1,3]
quickSort(arr,0,len(arr)-1)
print(arr)

'''
[1, 2, 3, 4, 5, 6, 7, 9]

'''
