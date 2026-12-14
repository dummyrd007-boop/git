l=[10,20,10]
# l=[1,2,3]
m=l.copy()
l.reverse()
if(l==m):
  print("yessss")
else:
  print("noooo")
# yessss


# 2nd approach

l=[1,2,1]
m=l[::-1]
if l==m:
  print("true")
else:
  print("false")
