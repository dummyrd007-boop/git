n=int(input("enter:"))
m=n
result=0
while n>0:
  digit=n%10
  result=result*10+digit
  n=n//10
if(m==result):
  print("palindrome number")
else:
  print("not a palindrome")
