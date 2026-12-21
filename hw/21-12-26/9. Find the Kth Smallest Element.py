arr= [9, 3, 6, 3, 1]
k = 3
ele=arr[0]

for i in range(len(arr)):
    mini=i
    for j in range(i+1,len(arr)):
        
        if arr[j]<arr[mini]:
            mini=j

    arr[i],arr[mini]=arr[mini],arr[i]

s=[]
c=0
for ch in arr:
    if ch not in s:
        s.append(ch)
        c+=1

        if c==k-1:
           print(ch)
           break


  '''
  3
  '''
