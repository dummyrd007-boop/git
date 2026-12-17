nums = [3, 0, 1]
def missing_number(nums):
    nums.sort()
    for i in range(len(nums)+1):
        if i!=nums[i]:
            return i
print(missing_number(nums))
        
