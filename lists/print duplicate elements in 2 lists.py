arr1=[10,19,88,99,9,100]
arr2=[20,30,44,99,10,19]
res=[]
for i in arr1:
  if i in arr2 and i not in res:
    res.append(i)
print(res)

# output:[10, 19, 99]

for ch in arr1:
  for ele in arr2:
    if ch==ele and ch not in res:
      res.append(ch)
print(res)
