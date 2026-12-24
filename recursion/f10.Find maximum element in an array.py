arr=[1,3,7,5,2]
def maxelement(arr,maxi=-1):
    
    if len(arr)==0:
        return maxi
    if arr[0]>maxi:
        maxi=arr[0]
    return maxelement(arr[1:],maxi)
print(maxelement(arr))

'''
7
'''
