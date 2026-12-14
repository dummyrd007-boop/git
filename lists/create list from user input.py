n=int(input("enter no of values : "))
res=[]
for i in range(n):
  val=int(input("enter a value : "))
  res.append(val)
print(res)

# enter no of values : 5
# enter a value : 11
# enter a value : 22
# enter a value : 33
# enter a value : 44
# enter a value : 55
# [11, 22, 33, 44, 55]

# using built in functions
n=map(int,input("enter 5 val: ").split())
n=list(n)
print(n)

# enter 5 val: 10 20 30 40 50
# [10, 20, 30, 40, 50]
