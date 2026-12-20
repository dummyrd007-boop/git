arr = [4, 4, 4, 2, 2, 7, 7, 9]
res={}
for ch in arr:
    if ch not in res:
        res[ch]=1
    else:
        res[ch]+=1
maxi=-1
smax=-1

for k,v in res.items():
    if v>maxi:
        smax=maxi
        maxi=v
        
    elif v!=maxi and v>smax:
        smax=v
        
l = [k for k, v in res.items() if v == smax]#important

if(len(l)==1):
    print(l[0])
elif(len(l)==0):
    print(-1)
else:
    print(min(l))

'''
2
'''
