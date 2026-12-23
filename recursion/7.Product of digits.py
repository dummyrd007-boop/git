 def product(n):
 if n<10:
      return n

 r=n%10
 return r*product(n//10)

print(product(5253))

'''
150
'''
