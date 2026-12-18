# store indices as values instead of storing their occurences
s = "egg"
t = "add"
def is_isomorphic(s, t):
    c=0
    res1={}
    res2={}
    for ch in range(len(s)):
        m=s[ch]
        if m not in res1:
            res1[m]=[ch]
        else :
            res1[m]+=[ch]
    for  ch in  range(len(t)):
        n=t[ch]
        if n not in res2:
            
            res2[n]=[ch]
        else :
            res2[n]+=[ch]
    if len(res1)!=len(res2):
        return False
    
    if list(res1.values())==list(res2.values()):
        return True
    return False

print(is_isomorphic(s, t))
    
