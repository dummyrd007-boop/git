s={} # empty dictionary
print(type(s))
d=set() # empty set
m={"age":30,"name":"Ram"}
print(m["age"])
print(m.get("name"))
for k,v in m.items():
  print(k,v)
m = {"name": "Ram", "skills": ["Python"]}
m["skills"].append("SQL")
print(m)
odd={i:i for i in range(1,5) if i%2!=0}
print(odd)
d={1:1,2:2,3:3,4:4,5:5}
m.update(d)
print(m)
d[1]=2
print(d)
d.pop(1)
d.popitem()
print(d)

del d[4]
print(d)
c={1:2,2:3,3:4}
for ch in c.values():
  print(ch)

# zip function
key=['one','two','three']
val=[1,2,3]  #output:{'one': 1, 'two': 2, 'three': 3}
print(dict(zip(key,val)))

d = {1: "Raj", 2: "Ganesh", 3: ["class"]}
d[3].extend(["students", "faculty"])
print(d)  # {1: 'Raj', 2: 'Ganesh', 3: ['class', 'students', 'faculty']}
