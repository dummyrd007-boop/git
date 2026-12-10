n=int(input("enter :"))
c=65
for i in range(1,n+1):
  for j in range(i):
    ans=c+j
    print(chr(ans),end=" ")
      
  print()

'''
enter :4
A 
A B 
A B C 
A B C D 
'''
