
l=[1,2,3,4,5]
k=2
# 1st method
for i in range(k+1,len(l)):
  print(l[i])
for j in range(k+1):
  print(l[j]) 

# 2nd method
print([*l[k+1:],*l[:k+1]])

# * is unpacking operator used to avoid [] else it would be [4,5] [1,2,3]

#                       (or) 
res=l[-k:]+l[0:-k]
print(res) # only till k<n after that it wont work


# 3rd method
for i in range(k):
  l.insert(0,l[-1])
  l.pop()
print(l)

# output:
# [4, 5, 1, 2, 3]


