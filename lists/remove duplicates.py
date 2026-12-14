l=[10,10,20,30,40,40,50,40]
count=0
res=[]
for ch in l:
  if ch not in res:
    res.append(ch)
print(res)

# [10, 20, 30, 40, 50]
