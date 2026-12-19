arr=[1,2,3]
target=2
for i in range(len(arr)):
    if arr[i]==target:
        res=i
        break
    else:
        res=-1
print(res)
