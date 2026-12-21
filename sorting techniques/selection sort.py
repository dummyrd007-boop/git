arr=[13,46,24,52,20,9]
ele=arr[0]

for i in range(len(arr)):
    mini=i
    for j in range(i+1,len(arr)):
        
        if arr[j]<arr[mini]:
            mini=j

    arr[i],arr[mini]=arr[mini],arr[i]
print(arr)
'''
[9, 13, 20, 24, 46, 52]

'''
