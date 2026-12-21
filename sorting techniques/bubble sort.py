arr=[13,46,24,52,20,9]
count=0
for i in range(len(arr)-1):
    for j in range(len(arr)-i-1):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
            count+=1
        if count==1:  #to stop when array is already sorted(BESTCASE)
            break

print(arr)

'''
[9, 13, 20, 24, 46, 52]
'''
