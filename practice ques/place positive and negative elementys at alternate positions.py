# place positive and negative ellements at alternate positions and add the remaining elements at last

nums=[1,2,3,-4,-1,4,-5]
p=[]
n=[]
res=[]
for e in nums:
    if e>=0:
        p.append(e)
    else:
        n.append(e)
i=0
j=0
k=0
diff=len(p)-len(n)
while i<len(p) and i<len(n):
    
        res.append(p[i])
        res.append(n[i])
        i+=1
res.extend(p[i:])  #to add remaining elements
res.extend(n[i:])
print(res)

#               OR


nums=[1,2,3,-4,-1,4,-5,-3,-5]
p=[]
n=[]
res=[]
for e in nums:
    if e>=0:
        p.append(e)
    else:
        n.append(e)
i=0
j=0
k=0
diff=len(p)-len(n)
while i<len(nums):
    if i%2==0 and j<len(p):
        res.append(p[j])
        j+=1
    elif i%2!=0 and k<len(n):
        res.append(n[k])
        k+=1
    
    elif j < len(p):
        res.append(p[j])
        j += 1
    else:
        res.append(n[k])
        k += 1
    i += 1
print(res) 

'''
[1, -4, 2, -1, 3, -5, 4]
'''
