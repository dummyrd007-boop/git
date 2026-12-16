arr=[77,8,0,55,22]
temp=arr[0]
arr[0]=arr[-1]
arr[-1]=temp
print(arr)

# or

l=[77,8,0,55,22]
m=l[0]
n=l[len(l)-1]
l.pop(len(l)-1)
l.insert(len(l),m)

l.pop(0)
l.insert(0,n)

print(l)

'''[22, 8, 0, 55, 77]'''
