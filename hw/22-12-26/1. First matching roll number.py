arr = [18, 12, 25, 12, 30]
target = 12
ans = -1  

for i in range(len(arr)):
    if arr[i] == target:
        ans = i 
        break   

print(ans) 
