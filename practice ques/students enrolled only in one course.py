# Given set of students enrolled in python,sql and java.print a sorted list of students enrolled in only one course

python={"A","B","C","D"}
java={"C","D","E","F"}
sql={"D","F","G"}
m=[]
m+=python
m+=java
m+=sql
res=[]
for ch in m:
    if m.count(ch)==1:
        res.append(ch)
res.sort()
print(res)
#          OR
python={"A","B","C","D"}
java={"C","D","E","F"}
sql={"D","F","G"}
res=[]
for ch in python:
    if ch not in java and ch not in sql:
        res.append(ch)
for ch in java:
    if ch not in python and ch not in sql:
        res.append(ch)

for ch in sql:
    if ch not in java and ch not in python:
        res.append(ch)

print(res)

'''
['A', 'B', 'E', 'G']

'''
