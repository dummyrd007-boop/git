arr = [5, 1, 2, 3, 2, 4, 6, 8]
count=1
maxi=1
for i in range(len(arr)-1):
    if arr[i+1]-arr[i]==1:
        count+=1
        maxi=max(count,maxi)
    else:
        count=1
print(maxi)

'''
4
'''
