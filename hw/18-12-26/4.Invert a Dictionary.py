data = {"a": 1, "b": 2, "c": 3}
def invert_dictionary(data):
    res={}
    for k,v in data.items():
        res[v]=k
    return res
print(invert_dictionary(data))
