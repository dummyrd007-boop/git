

def countdigits(n):
     
     if n==0:
          return 0
     
     
     return 1+countdigits(n//10)

print(countdigits(5255))

'''
4
'''

#                            OR



n=123

def countdigits(n):
     c=0
     if n==0:
          return 0
     
     c+=1
     return c+countdigits(n//10)

print(countdigits(n))

'''
3
'''
