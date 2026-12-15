d={'a':10,'b':None,'c':30,'d':None}
m={}
for k,v in d.items():
  if d[k]!=None:
    m[k]=v
print(m)

# or
d={'a':10,'b':None,'c':30,'d':None}
m={}
for i in d:
  if d[i]==None:
    continue
  else:
    m[i]=d[i]
print(m)


# or 
d={'a':10,'b':None,'c':30,'d':None}
m={}
for i in d:
  if d[i]is not None:
      m[i]=d[i]
print(m)
'''
{'a': 10, 'c': 30}
'''
