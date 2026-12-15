d = {'b': 3, 'a': 1, 'c': 2}
res = dict(sorted(d.items(), key=lambda x: x[1]))
print(res)  # Output: {'a': 1, 'c': 2, 'b': 3}
