# using built-in
arr=[10,19,88,99,9,100]
arr.sort(reverse=True)
print(arr[1])

# without

arr=[10,19,88,99,9,100]
maxi=-1
smax=-1
for ch in arr:
  if ch>maxi:
    smax=maxi
    maxi=ch
    
print(smax)
