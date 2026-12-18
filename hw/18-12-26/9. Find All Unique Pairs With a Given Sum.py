nums = [2, 4, 2, 4]
target = 6
def find_pairs(nums, target):
    l=[]
    nums.sort()
    left=0
    right=len(nums)-1
    while left<right:
        if nums[left]+nums[right]==target:
            r=(nums[left],nums[right])
            if r not in l:
                l.append(r)
            left += 1    
            right -= 1
        elif nums[left]+nums[right]<target:
            left+=1
        else:
            right-=1
    return l
print(find_pairs(nums, target))
            
