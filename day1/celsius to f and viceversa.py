scale=input("Enter d for celsius and f for fahrenheit ")
temp=float(input("enter temperature"))
if scale== 'd':
  temp=(temp)*(9/5)+32
  print(f"{temp}F")
else :
  temp=(temp-32)*(5/9)
  print(f"{temp}C")
  
