def infix_to_postfix(exp):
    stack=[]
    result=[]
    p={'+':1,'-':1,'*':2,'/':2,'%':2,'^':3}
    for ch in exp:
        if ch.isalnum():
            result.append(ch)
        elif ch=='(':
            stack.append(ch)
        elif ch==')':
            while stack[-1]!='(':
                result.append(stack.pop())
            stack.pop()
        else:
            while stack and stack[-1] !='(':
                top=stack[-1]
                if p[top]>p[ch] or (p[top]==p[ch] and ch!='^'):
                    result.append(stack.pop())
                else:
                    break
            stack.append(ch)
    while stack:
        result.append(stack.pop())
    return "".join(result)

print(infix_to_postfix("A+B*(C-D)"))

'''
ABCD-*+
'''
