s="leetcode"
def first_unique_char(s):
    res={}
    for i in s:
        if i not in res:
            res[i]=1
        else:
            res[i]+=1
    for k,v in res.items():
        if v==1:
            return k
        else:
            return -1
print(first_unique_char(s))
