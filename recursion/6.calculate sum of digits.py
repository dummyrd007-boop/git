def sum(n):
     if n<10:
          return n
          

     r=n%10
     return r+sum(n//10)

print(sum(5253))

'''
150
'''
