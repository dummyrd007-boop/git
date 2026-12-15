words=["apple","ant","bat","banana"]
res={}
for word in words:
    first=word[0]
    if first in res:
        res[first].append(word)
    else:
        res[first]=[word]
print(res)

'''
{'a': ['apple', 'ant'], 'b': ['bat', 'banana']}

'''
