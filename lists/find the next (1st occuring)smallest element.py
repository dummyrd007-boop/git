arr=[4,8,5,2,25]
res=[]
maxi=-1
for i in range(len(arr)):
    ch=arr[i]
    for j in range(i+1,len(arr)):
        if arr[j]<ch:
            maxi=arr[j]
            break
        else:
            maxi=-1
       
    res.append(maxi)
print(res)
    
'''
[2, 5, 2, -1, -1]

'''
