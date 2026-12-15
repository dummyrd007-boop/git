s="python is a easy python is powerful"
words=s.split()
# print(words)
res={}
c=0
for ch in words:
    if ch not in res:
        res[ch]=1
    else:
        res[ch]+=1
print(res)

'''
{'python': 2, 'is': 2, 'a': 1, 'easy': 1, 'powerful': 1}
'''
