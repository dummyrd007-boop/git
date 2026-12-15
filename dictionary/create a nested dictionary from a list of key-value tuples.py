data=[('a',10),('b',20),('c',30)]
j=0
res={}
for i in range(len(data)):
    k=data[i][j]
    v=dict(zip(['value'],[data[i][j+1]]))
    res[k]=v
print(res)

data=[('a',10),('b',20),('c',30)]
res={}
for k,v in data:
    res[k]={'value':v}
print(res)

'''
{'a': {'value': 10}, 'b': {'value': 20}, 'c': {'value': 30}}
'''
