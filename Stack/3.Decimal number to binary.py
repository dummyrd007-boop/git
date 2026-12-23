num=13
stack=[]
while num>0:
    r=num%2
    stack.append(r)
    num=num//2
res=""
for i in range(len(stack)-1,-1,-1):
    res+=str(stack[i])

print(res)

#        OR

num=13
stack=[]
while num>0:
    r=num%2
    stack.append(r)
    num=num//2

while stack:
    print(stack.pop(),end="")

'''
1101
'''
