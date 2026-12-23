n=5 # range(number of terms)
def sum(n):
    if n==0:
        return 0
        
    return n+sum(n-1)

print(sum(5))

'''
15

'''
