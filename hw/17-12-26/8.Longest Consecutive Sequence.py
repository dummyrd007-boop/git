nums = [0, 3, 7, 2, 5, 8, 4, 6, 1]
def longest_consecutive(nums):
    c=1
    maxi=1
    nums.sort()
    for i in range(1,len(nums)):
        
        if(nums[i]-nums[i-1]==1):
            c+=1
            maxi=max(maxi,c)
        elif nums[i] == nums[i - 1]:
            continue 
        else:
            c=1
    return maxi
print(longest_consecutive(nums))
    
            
