d={'a':1,'b':2,'c':1,'d':4}
m=d.copy()
for k,v in d.items():
    if v%2!=0:
        del m[k]
print(m)

'''
{'b': 2, 'd': 4}
'''
