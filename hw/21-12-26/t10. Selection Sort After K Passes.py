arr= [8, 5, 2, 9, 1]
k=2


for i in range(k):
    mini=i
    for j in range(i+1,len(arr)):
        
        if arr[j]<arr[mini]:
            mini=j

    arr[i],arr[mini]=arr[mini],arr[i]
print(arr)

'''
[1, 2, 5, 9, 8]
'''
