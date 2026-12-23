s="Hello"
n=len(s)
def reverse(n):
    if n==-1:
        return
    
    print(s[n],end="")
    reverse(n-1)
        
    

reverse(n-1)


#      OR 

s="Hello"
def rev(s):
     if len(s)==0:
          return s
     return rev(s[1:])+s[0]

print(rev(s))

'''
olleH
'''
