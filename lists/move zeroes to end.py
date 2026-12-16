arr=[77,8,0,55,0,1,0,5,22]
m=[]
c=0
for ch in arr:
    if ch!=0:
        m.append(ch)
    else:
        c+=1
for i in range(c):
    m.append(0)
print(m)

'''
[77, 8, 55, 1, 5, 22, 0, 0, 0]
'''
