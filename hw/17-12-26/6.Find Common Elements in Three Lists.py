a = [1, 2, 2, 3, 4]
b = [2, 3, 5] 
c = [0, 2, 3, 6]
def common_elements(a, b, c):
    l=set(a).intersection(set(b))
    m=l.intersection(set(c))
    return list(m)
print(common_elements(a, b, c))
    
