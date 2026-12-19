arr=[1,2,3,4,5,6,7,8]
k=3
res=[]
i=0
while i<len(arr):
        end = min(i + k - 1, len(arr) - 1)
        for j in range(end,i-1,-1):
            res.append(arr[j])
        i+=k
print(res)

'''
[3, 2, 1, 6, 5, 4, 8, 7]
'''
