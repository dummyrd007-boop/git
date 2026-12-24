arr=[33,10,40,11,22,3,11]
# with built in
arr.sort()
n=len(arr)
print(arr[n-1]-arr[0])



# without
diff=0
maxi=0
for i in range(len(arr)):
  for j in range(i+1,len(arr)):
    diff=abs(arr[j]-arr[i])
    
    if diff>maxi:
      maxi=diff
print(maxi)
      
# output:37
      
