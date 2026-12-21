# count digits strictly greater than neighbors(left and right digit)
# ignore 1st and last digits as they dont have left and right elements respectively

n=5839274
s=str(n)
c=0
for i in range(1,len(s)-1):
    if s[i]>s[i-1] and s[i]>s[i+1]:
        c+=1
print(c)

'''
3
'''
