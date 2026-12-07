# my approach
# ebill=float(input("enter the e-bill "))
# amount=0
# if ebill>=100:
#   ebill=ebill-100
#   if ebill>=100:
#     ebill=ebill-100
#     amount=100*5
#     if ebill>=100:
#       ebill=ebill-100
#       amount+=100*10
#       if ebill>=100:
#        amount+=ebill*20
      
#     else:
#       amount+=ebill*10
    
  
#   else:
#     amount+=ebill*5
   
# else:
#   print("free")
# print(amount)


units=int(input("enter "))
if units>0 and units<=100:
  print("free")
elif units>100 and units<=200:
  bill=(units-100)*5
  print(bill)
elif units>200 and units<=300:
  bill=(100*5)+(units-200)*20
  print(bill)
else:
  bill=(100*5)+(100*10)+(units-300)*20
  print(bill)
