arr =  [4, -2, 7, 0, -2]
for i in range(len(arr)):
    j=i
    while j>0 and arr[j]<arr[j-1]:
        arr[j],arr[j-1]=arr[j-1],arr[j]
        j-=1
print(arr)
'''
[-2, -2, 0, 4, 7]
'''
