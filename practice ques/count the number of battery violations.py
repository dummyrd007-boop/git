# if the battery percentage>100 or battery percentage<0 then it is a violation.count the number of violations
battery=80
changes=[30,-50,-70,20]
c=0
for ch in changes:
    battery+=ch
    if battery>100:
        battery=100
        c+=1
    elif battery<0:
        battery=0
        c+=1
print("Final battery: ",battery)
print("Limit violations: ",c)

'''
Final battery:  20
Limit violations:  2
'''
