d={'a':1,'b':2,'c':1}
res={}

for i in d:
    ch=d[i]
    if ch in res:
       res[ch].append(i)
    else:
        res[ch]=[i]
print(res)
#              or


for k,v in d.items():
    if v in res:
        res[v].append(k)
    else:
        res[v]=[k]
print(res)


'''
{1: ['a', 'c'], 2: ['b']}
'''
