arr = [2, 7, 11, 15]
target = 19
prev = 0
i = 0               
j = len(arr) - 1
ans = 0

while i < j:        
    if arr[i] + arr[j] <= target:
        prev = arr[i] + arr[j]
        if prev > ans and ans <= target:
            ans = prev
        i += 1      
    else:
        j -= 1      

print(ans)

'''
18
'''
