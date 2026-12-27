m="5 2 + 3 *"
s=m.split()
stack=[]
for ch in s:
    
    if ch=="+":
        b=stack.pop()
        a=stack.pop()
        stack.append(a+b)
    elif ch=="*":
        b=stack.pop()
        a=stack.pop()
        stack.append(a*b)
    else :
        stack.append(int(ch))
print(stack[0])
        
    
