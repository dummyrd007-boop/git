arr1=[10,19,88,99,9,100]
arr2=[20,30,44,99,10,19]
res=[]
for i in arr1:
  if i in arr2 and i not in res:
    res.append(i)
print(res)

# output:[10, 19, 99]
