a = [1, 1, 2]
b = [1, 2, 2]
def same_frequency(a, b):
    r1={}
    r2={}
    for i in a:
        if i not in r1:
            r1[i]=1
        else:
            r1[i]+=1
    for i in b:
        if i not in r2:
            r2[i]=1
        else:
            r2[i]+=1
    if len(r1)!=len(r2):
        return False
    for k,v in r1.items():
        if r1[k]!=r2[k]:
            return False
    return True
print(same_frequency(a, b))
    
