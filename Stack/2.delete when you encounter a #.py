s="abc##d"
stack=[]
for ch in s:
    if ch!='#':
        stack.append(ch)

    else:
        stack.pop()
print("".join(stack))

'''
ad
'''
