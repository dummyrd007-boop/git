import math
hours=float(input("enter hours: "))
hours=math.ceil(hours)
cost=0
if hours<=0:
  print("invalid input") 
elif hours<=2:
  cost=30
  print(cost)
elif hours>2 and hours<10:
  cost=30+(hours-2)*10
  print(cost)
elif hours>10:
  cost=100
  print(cost)
