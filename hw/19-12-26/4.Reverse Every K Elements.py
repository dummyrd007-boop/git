# important

arr = [1, 2, 3, 4, 5, 6, 7, 8]
k = 3
res=[]
for i in range(0,len(arr),k):
    end=min(len(arr)-1,i+k-1)
    for j in range(end,i-1,-1):
        res.append(arr[j])
print(res)

'''
[3, 2, 1, 6, 5, 4, 8, 7]
'''
