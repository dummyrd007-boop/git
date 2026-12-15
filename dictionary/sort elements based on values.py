d = {'b': 3, 'a': 1, 'c': 2}
res = dict(sorted(d.items(), key=lambda x: x[1]))
print(res)  # Output: {'a': 1, 'c': 2, 'b': 3}


#                 OR

d = {'b': 3, 'a': 1, 'c': 2}

l = sorted(d.values())
res = {}

for i in range(len(l)):
    for k in d:
        if d[k] == l[i]:
            res[k] = l[i]

print(res)  # Output: {'a': 1, 'c': 2, 'b': 3}
