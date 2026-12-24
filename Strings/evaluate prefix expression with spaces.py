s="* + 2 3 4"
stack=[]
n=s.split()
for ch in reversed(n):
    if ch not in "*+" :
        stack.append(int(ch))
    else:            
        b=stack.pop()
        a=stack.pop()
        if ch=='+':
            stack.append(a+b)
        elif ch=="*":
            stack.append(a*b)
        
print(stack[0])

'''
20
'''
