l=[10,20,30]
l.append(40)
l.insert(0,0)
print(l)
print(l.count(10))
l.pop()
print(l)
l.pop(0)
print(l)
print(id(l))
l2=[1,2,5,3]
l2.sort()

print(l2)
l3=[1,2,5,3]
l3.sort(reverse=True)
print(l3)
l4=l3
print(id(l3))
print(id(l4))

l5=l3.copy()
print(id(l5))
l6=[1,5,6]
l5.clear()
l6.reverse()
print(l5)
print(l6)

l7=[1,2,1]*2
print(l7)
for ch in l7:
  print(ch)

n=[1,1,3]
m=[2,2,2]
n.extend(m)
print(n)

# list comprehension
m=[1,2,3,4,5,6]
res=[ch for ch in m if ch %2==0]
sq=[ch**2 for ch in m]
print(res)
print(sq)

# all and any function
q=[1,2,3,0]
print(all(q))
print(any(q))


'''
OUTPUT:
[0, 10, 20, 30, 40]
1
[0, 10, 20, 30]
[10, 20, 30]
134580005519488
[1, 2, 3, 5]
[5, 3, 2, 1]
134580003188352
134580003188352
134580003176576
[]
[6, 5, 1]
[1, 2, 1, 1, 2, 1]
1
2
1
1
2
1
[1, 1, 3, 2, 2, 2]
[2, 4, 6]
[1, 4, 9, 16, 25, 36]

False
True
'''
