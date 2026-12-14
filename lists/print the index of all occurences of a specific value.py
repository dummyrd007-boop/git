val=10
arr=[20,10,30,44,10,99,10,19,10]
res=[]

for i in range(len(arr)):
  ch=arr[i]
  if ch==val:
    res.append(i)
print(res)
