n=5 # range(number of terms)
def fib(n):
    if n==0:
        return 0
    if n==1:
        return 1
    return fib(n-2)+fib(n-1)

for i in range(n):
    print(fib(i),end=" ")


'''
0 1 1 2 3 
'''
