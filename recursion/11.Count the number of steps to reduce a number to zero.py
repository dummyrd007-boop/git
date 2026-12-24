# Count the number of steps to reduce a  non-negative integer to zero.if number is even ,divide it by 2 ,otherwise subtract 1

n=20
def countsteps(n):
    if n==0:
        return 0
    elif n%2==0:
        n=n//2
    else:
        n-=1
    return 1+countsteps(n)

print(countsteps(n))

'''
6
'''
