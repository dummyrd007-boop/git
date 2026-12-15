d={1:"Raj",2:"Ganesh",3:"class"}
m={}
for k,v in d.items():
  m[v]=k
print(m)


#              or
res={v:k for k,v in d.items()}
print(res)

'''
{'Raj': 1, 'Ganesh': 2, 'class': 3}
'''
