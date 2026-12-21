l=[]
s="ab#cd##ef#g"
for ch in s:
    if ch!="#":
        l.append(ch)
    else:
        l.pop()
print("".join(l))

'''
aeg
'''
